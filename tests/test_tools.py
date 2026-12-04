"""Behavioral checks for local installation, evidence recording and evaluation accounting."""

import hashlib
import importlib.util
import json
import os
import signal
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]


def module(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / 'scripts' / f'{name}.py')
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


skills = module('skills')
receipt = module('record_check')
evaluation = module('eval_summary')


class InstallerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name).resolve()
        self.bundle = self.base / 'bundle'
        self.target = self.base / 'consumer' / '.agents' / 'skills'
        for name in ('alpha', 'beta'):
            path = self.bundle / 'skills' / name
            path.mkdir(parents=True)
            (path / 'SKILL.md').write_text(f'---\nname: {name}\ndescription: Test fixture.\n---\nOriginal\n')
            (path / 'references').mkdir()
            (path / 'references' / 'detail.txt').write_text('resource\n')
        (self.bundle / 'catalog.json').write_text(json.dumps({
            'version': '0.1.0',
            'skills': [{'name': n, 'purpose': 'Test fixture'} for n in ('alpha', 'beta')],
            'packs': {'both': ['alpha', 'beta']},
        }))

    def install(self, names=('alpha',), **kwargs):
        return skills.install(self.bundle, self.target, list(names), **kwargs)

    def test_new_install_is_self_contained_and_unchanged_is_noop(self):
        result = self.install()
        self.assertEqual(result['changed'], ['alpha'])
        self.assertEqual((self.target / 'alpha/references/detail.txt').read_text(), 'resource\n')
        manifest = self.target / skills.MANIFEST
        stamp = manifest.stat().st_mtime_ns
        self.assertEqual(self.install()['unchanged'], ['alpha'])
        self.assertEqual(manifest.stat().st_mtime_ns, stamp)

    def test_dry_run_creates_no_target(self):
        result = self.install(names=('alpha', 'beta'), dry_run=True)
        self.assertEqual(result['changed'], ['alpha', 'beta'])
        self.assertFalse(self.target.exists())

    def test_unmanaged_destination_is_preserved(self):
        (self.target / 'alpha').mkdir(parents=True)
        local = self.target / 'alpha/SKILL.md'
        local.write_text('user-owned')
        with self.assertRaisesRegex(ValueError, 'unmanaged'):
            self.install(update=True)
        self.assertEqual(local.read_text(), 'user-owned')
        self.assertFalse((self.target / skills.MANIFEST).exists())

    def test_local_modification_addition_and_deletion_are_preserved(self):
        self.install()
        path = self.target / 'alpha/references/detail.txt'
        for change in ('modify', 'add', 'delete'):
            with self.subTest(change=change):
                path.write_text('resource\n')
                extra = self.target / 'alpha/local.txt'
                extra.unlink(missing_ok=True)
                if change == 'modify':
                    path.write_text('local edit')
                elif change == 'add':
                    extra.write_text('local file')
                else:
                    path.unlink()
                before = skills.files_in(self.target / 'alpha')
                with self.assertRaisesRegex(ValueError, 'Local edits'):
                    self.install(update=True)
                self.assertEqual(skills.files_in(self.target / 'alpha'), before)

    def test_update_requires_opt_in_and_dry_run_does_not_apply_it(self):
        self.install()
        source = self.bundle / 'skills/alpha/references/detail.txt'
        destination = self.target / 'alpha/references/detail.txt'
        source.write_text('new version')
        with self.assertRaisesRegex(ValueError, '--update'):
            self.install()
        self.assertEqual(self.install(update=True, dry_run=True)['changed'], ['alpha'])
        self.assertEqual(destination.read_text(), 'resource\n')
        self.assertEqual(self.install(update=True)['changed'], ['alpha'])
        self.assertEqual(destination.read_text(), 'new version')
        self.assertEqual(self.install()['unchanged'], ['alpha'])

    def test_preflight_all_selected_before_any_skill_changes(self):
        self.install(names=('beta',))
        (self.target / 'beta/SKILL.md').write_text('local beta')
        manifest = (self.target / skills.MANIFEST).read_bytes()
        with self.assertRaisesRegex(ValueError, 'Local edits'):
            self.install(names=('alpha', 'beta'), update=True)
        self.assertFalse((self.target / 'alpha').exists())
        self.assertEqual((self.target / skills.MANIFEST).read_bytes(), manifest)

    def test_unsafe_names_are_rejected_without_mutation(self):
        for name in ('../escape', '/tmp/escape', '..', 'alpha/beta', 'UPPER', 'a' * 65):
            with self.subTest(name=name), self.assertRaises(ValueError):
                self.install(names=(name,))
        self.assertFalse(self.target.exists())

    def test_symlinked_resource_is_rejected(self):
        (self.bundle / 'skills/alpha/references/link').symlink_to('/etc/hosts')
        with self.assertRaisesRegex(ValueError, '[Ss]ymlink'):
            self.install()
        self.assertFalse(self.target.exists())

    def test_symlinked_source_parent_is_rejected(self):
        real = self.base / 'source-outside'
        (self.bundle / 'skills').rename(real)
        (self.bundle / 'skills').symlink_to(real, target_is_directory=True)
        with self.assertRaisesRegex(ValueError, '[Ss]ymlink'):
            self.install()
        self.assertFalse(self.target.exists())

    def test_symlinked_target_ancestor_is_rejected(self):
        real = self.base / 'outside'
        real.mkdir()
        (self.base / 'consumer').symlink_to(real, target_is_directory=True)
        with self.assertRaisesRegex(ValueError, '[Ss]ymlink'):
            self.install()
        self.assertEqual(list(real.iterdir()), [])

    def test_symlinked_manifest_and_destination_are_rejected(self):
        self.target.mkdir(parents=True)
        outside = self.base / 'outside.json'
        outside.write_text('{"schema_version":1,"skills":{}}')
        manifest = self.target / skills.MANIFEST
        manifest.symlink_to(outside)
        with self.assertRaisesRegex(ValueError, '[Ss]ymlink'):
            self.install()
        manifest.unlink()
        (self.target / 'alpha').symlink_to(self.bundle / 'skills/alpha', target_is_directory=True)
        with self.assertRaises(ValueError):
            self.install(update=True)
        self.assertEqual(outside.read_text(), '{"schema_version":1,"skills":{}}')

    def test_mutation_during_staging_is_not_overwritten(self):
        self.install()
        (self.bundle / 'skills/alpha/references/detail.txt').write_text('incoming')
        destination = self.target / 'alpha/references/detail.txt'
        original_copy = skills.shutil.copytree

        def copy_then_edit(*args, **kwargs):
            result = original_copy(*args, **kwargs)
            destination.write_text('concurrent local work')
            return result

        with mock.patch.object(skills.shutil, 'copytree', side_effect=copy_then_edit):
            with self.assertRaisesRegex(ValueError, '(changed|edits|[Cc]oncurrent)'):
                self.install(update=True)
        self.assertEqual(destination.read_text(), 'concurrent local work')

    def test_apply_failure_restores_previous_skills_and_manifest(self):
        self.install(names=('alpha', 'beta'))
        manifest = (self.target / skills.MANIFEST).read_bytes()
        original = {n: skills.files_in(self.target / n) for n in ('alpha', 'beta')}
        for name in ('alpha', 'beta'):
            (self.bundle / 'skills' / name / 'SKILL.md').write_text('incoming')
        original_replace = Path.replace

        def fail_manifest(path, target):
            if Path(target).name == skills.MANIFEST:
                raise OSError('simulated manifest failure')
            return original_replace(path, target)

        with mock.patch.object(Path, 'replace', fail_manifest):
            with self.assertRaisesRegex(OSError, 'simulated'):
                self.install(names=('alpha', 'beta'), update=True)
        self.assertEqual((self.target / skills.MANIFEST).read_bytes(), manifest)
        for name in ('alpha', 'beta'):
            self.assertEqual(skills.files_in(self.target / name), original[name])

    def test_malformed_manifest_is_rejected_before_installation(self):
        self.target.mkdir(parents=True)
        for value in ([], {'schema_version': 1, 'skills': {'alpha': 'invalid'}}):
            with self.subTest(value=value):
                (self.target / skills.MANIFEST).write_text(json.dumps(value))
                with self.assertRaisesRegex(ValueError, 'manifest'):
                    self.install()
                self.assertFalse((self.target / 'alpha').exists())


class ReceiptTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name).resolve()
        self.repo = self.base / 'repo'
        self.repo.mkdir()
        subprocess.run(['git', 'init', '-q', str(self.repo)], check=True)
        self.git('config', 'user.email', 'test@example.invalid')
        self.git('config', 'user.name', 'Local Test Fixture')
        (self.repo / 'tracked.txt').write_text('baseline\n')
        self.git('add', 'tracked.txt')
        self.git('commit', '-qm', 'baseline')
        self.output = self.base / 'receipt'

    def git(self, *args):
        return subprocess.check_output(['git', '-C', str(self.repo), *args], stderr=subprocess.PIPE)

    def run_check(self, code, **kwargs):
        return receipt.record(self.repo, self.output, [sys.executable, '-c', code], **kwargs)

    def test_success_records_raw_logs_and_does_not_claim_acceptance(self):
        result = self.run_check('import sys;print("actual stdout");print("actual stderr",file=sys.stderr)')
        self.assertEqual(result['exit_code'], 0)
        self.assertEqual(result['status'], 'completed')
        self.assertTrue(result['same_candidate'])
        self.assertTrue(result['candidate_before']['clean'])
        self.assertEqual(result['acceptance'], 'unreviewed')
        self.assertIsNone(result['test_counts'])
        for name, digest in result['logs'].items():
            self.assertEqual(digest, hashlib.sha256((self.output / name).read_bytes()).hexdigest())
        self.assertEqual(json.loads((self.output / 'receipt.json').read_text()), result)

    def test_nonzero_exit_is_retained(self):
        result = self.run_check('import sys;print("FAIL expected 1 got 0");sys.exit(7)')
        self.assertEqual(result['exit_code'], 7)
        self.assertEqual(result['status'], 'completed')
        self.assertIn('FAIL', (self.output / 'stdout.log').read_text())
        self.assertEqual(result['acceptance'], 'unreviewed')

    def test_dirty_candidate_is_identified_without_being_rejected(self):
        (self.repo / 'tracked.txt').write_text('dirty\n')
        (self.repo / 'untracked.txt').write_text('new\n')
        result = self.run_check('print("ran on dirty candidate")')
        self.assertFalse(result['candidate_before']['clean'])
        self.assertTrue(result['same_candidate'])
        self.assertEqual(result['candidate_before']['untracked'][0]['path'], 'untracked.txt')

    def test_tracked_changes_during_check_change_candidate(self):
        result = self.run_check('from pathlib import Path;Path("tracked.txt").write_text("changed")')
        self.assertFalse(result['same_candidate'])
        self.assertNotEqual(result['candidate_before']['diff_sha256'], result['candidate_after']['diff_sha256'])

    def test_new_and_existing_untracked_content_change_candidate(self):
        (self.repo / 'untracked.txt').write_text('before')
        result = self.run_check('from pathlib import Path;Path("untracked.txt").write_text("after");Path("new.txt").write_text("new")')
        self.assertFalse(result['same_candidate'])
        self.assertEqual(len(result['candidate_after']['untracked']), 2)
        self.assertNotEqual(result['candidate_before']['fingerprint'], result['candidate_after']['fingerprint'])

    def test_reused_output_and_in_repo_output_are_refused(self):
        with self.assertRaises(ValueError):
            receipt.record(self.repo, self.repo / 'receipts', [sys.executable, '-c', 'pass'])
        self.assertFalse((self.repo / 'receipts').exists())
        self.output.mkdir()
        with self.assertRaises(FileExistsError):
            self.run_check('raise AssertionError("must not run")')

    def test_launch_error_still_produces_a_receipt(self):
        result = receipt.record(self.repo, self.output, [str(self.base / 'missing-executable')])
        self.assertEqual(result['status'], 'launch-error')
        self.assertIsNone(result['exit_code'])
        self.assertTrue((self.output / 'launch-error.txt').exists())
        self.assertTrue((self.output / 'receipt.json').exists())

    @unittest.skipUnless(os.name == 'posix', 'Process-group behavior requires POSIX')
    def test_timeout_kills_child_that_ignores_termination(self):
        late = self.base / 'late-write'
        pidfile = self.base / 'child-pid'
        child = ('import os,signal,time;from pathlib import Path;'
                 'signal.signal(signal.SIGTERM,signal.SIG_IGN);'
                 f'Path({str(pidfile)!r}).write_text(str(os.getpid()));'
                 f'time.sleep(0.8);Path({str(late)!r}).write_text("survived");time.sleep(10)')
        parent = ('import subprocess,sys,time;'
                  f'subprocess.Popen([sys.executable,"-c",{child!r}]);time.sleep(10)')
        try:
            result = self.run_check(parent, timeout=0.4)
            self.assertEqual(result['status'], 'timeout')
            self.assertTrue(pidfile.exists(), 'Child must start for this test to exercise cleanup')
            time.sleep(0.6)
            self.assertFalse(late.exists(), 'A descendant continued writing after the timeout receipt')
        finally:
            if pidfile.exists():
                try:
                    os.kill(int(pidfile.read_text()), signal.SIGKILL)
                except ProcessLookupError:
                    pass

    def test_staged_change_canceled_in_worktree_is_still_dirty(self):
        (self.repo / 'tracked.txt').write_text('staged')
        self.git('add', 'tracked.txt')
        (self.repo / 'tracked.txt').write_text('baseline\n')
        result = self.run_check('pass')
        self.assertFalse(result['candidate_before']['clean'])

    def test_cli_rejects_candidate_mutation(self):
        result = subprocess.run([
            sys.executable, str(ROOT / 'scripts/record_check.py'),
            '--repo', str(self.repo), '--out', str(self.output), '--',
            sys.executable, '-c', 'from pathlib import Path;Path("new.txt").write_text("created")'
        ], capture_output=True, text=True)
        self.assertEqual(result.returncode, 126, result.stderr)
        self.assertFalse(json.loads(result.stdout)['same_candidate'])

    def test_partial_repository_scope_is_rejected(self):
        child = self.repo / 'child'
        child.mkdir()
        with self.assertRaisesRegex(ValueError, 'worktree root'):
            receipt.record(child, self.output, [sys.executable, '-c', 'pass'])
        self.assertFalse(self.output.exists())

    def test_submodule_is_rejected_instead_of_false_identity(self):
        head = self.git('rev-parse', 'HEAD').decode().strip()
        self.git('update-index', '--add', '--cacheinfo', f'160000,{head},vendor')
        with self.assertRaisesRegex(ValueError, 'Submodules'):
            self.run_check('pass')
        self.assertFalse(self.output.exists())

    def test_invalid_timeout_is_rejected_before_launch(self):
        for timeout in (0, -1, float('nan'), float('inf')):
            with self.subTest(timeout=timeout), self.assertRaisesRegex(ValueError, 'finite'):
                self.run_check('raise AssertionError("must not run")', timeout=timeout)
        self.assertFalse(self.output.exists())


def attempt(**changes):
    row = {'protocol': 'v1', 'task': 'consumer', 'arm': 'baseline', 'attempt': 1,
           'status': 'completed', 'artifact_accepted': True, 'delivery_accepted': True,
           'accounting_complete': True, 'tokens': 100, 'cost_usd': 1.0, 'elapsed_seconds': 2.0}
    row.update(changes)
    return row


class EvaluationTests(unittest.TestCase):
    def test_failure_costs_remain_in_accepted_delivery_denominator(self):
        group = evaluation.summarize([
            attempt(), attempt(attempt=2, status='timeout', delivery_accepted=False, cost_usd=3.0, tokens=400)
        ])['groups'][0]
        self.assertEqual(group['attempts'], 2)
        self.assertEqual(group['statuses'], {'completed': 1, 'timeout': 1})
        self.assertEqual(group['known_cost_usd'], 4.0)
        self.assertEqual(group['cost_per_accepted_delivery_usd'], 4.0)
        self.assertEqual(group['known_tokens'], 500)

    def test_unknown_metrics_and_acceptance_are_not_imputed(self):
        group = evaluation.summarize([
            attempt(), attempt(attempt=2, status='interrupted', artifact_accepted=None,
                               delivery_accepted=None, accounting_complete=False,
                               cost_usd=None, tokens=None, elapsed_seconds=None)
        ])['groups'][0]
        self.assertEqual(group['unknown_delivery_results'], 1)
        self.assertEqual(group['cost_observations'], 1)
        self.assertEqual(group['token_observations'], 1)
        self.assertFalse(group['complete_accounting'])
        self.assertIsNone(group['cost_per_accepted_delivery_usd'])
        self.assertEqual(group['elapsed_observations'], 1)

    def test_zero_accepted_has_no_cost_per_success(self):
        group = evaluation.summarize([attempt(delivery_accepted=False)])['groups'][0]
        self.assertTrue(group['complete_accounting'])
        self.assertEqual(group['delivery_accepted'], 0)
        self.assertIsNone(group['cost_per_accepted_delivery_usd'])

    def test_protocol_task_and_arm_are_never_pooled(self):
        result = evaluation.summarize([
            attempt(), attempt(protocol='v2'), attempt(task='other'), attempt(arm='skill')
        ])
        self.assertEqual(len(result['groups']), 4)
        self.assertTrue(all(g['attempts'] == 1 for g in result['groups']))

    def test_duplicate_attempt_is_rejected(self):
        with self.assertRaisesRegex(ValueError, 'Duplicate'):
            evaluation.summarize([attempt(), attempt()])

    def test_delivery_cannot_be_accepted_without_artifact(self):
        for artifact in (False, None):
            with self.subTest(artifact=artifact), self.assertRaises(ValueError):
                evaluation.summarize([attempt(artifact_accepted=artifact)])

    def test_invalid_measurements_are_rejected(self):
        for key in ('tokens', 'cost_usd', 'elapsed_seconds'):
            for value in (-1, True, '100', float('inf'), float('nan')):
                with self.subTest(key=key, value=value), self.assertRaises(ValueError):
                    evaluation.summarize([attempt(**{key:value})])

    def test_no_runs_is_not_an_evaluation(self):
        with self.assertRaisesRegex(ValueError, '[Nn]o attempts'):
            evaluation.summarize([])

    def test_all_missing_cost_is_distinguishable_from_measured_zero(self):
        unknown = evaluation.summarize([attempt(cost_usd=None, tokens=None, accounting_complete=False)])['groups'][0]
        zero = evaluation.summarize([attempt(cost_usd=0, tokens=0)])['groups'][0]
        self.assertEqual(unknown['cost_observations'], 0)
        self.assertFalse(unknown['complete_accounting'])
        self.assertIsNone(unknown['cost_per_accepted_delivery_usd'])
        self.assertEqual(zero['cost_observations'], 1)
        self.assertTrue(zero['complete_accounting'])
        self.assertEqual(zero['cost_per_accepted_delivery_usd'], 0)


if __name__ == '__main__':
    unittest.main()

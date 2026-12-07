# Verify [project journey]

Use this as an output scaffold only when the project lacks a reusable path. Replace fields with actual project facts, remove irrelevant sections, and keep the result in the consuming repository. Prefer its existing harness and layout. Do not leave placeholders in a delivered procedure.

## Purpose and acceptance

- User action and intended result:
- Requirement or preserved contract:
- Covered failure paths and excluded behavior:

## Launch

- Exact setup/build/start command and working directory:
- Prerequisites, isolated data, migrations/seed input:
- Usable readiness condition, or short-lived CLI invocation:

## Doctor

- Candidate/source and executable identity:
- Read-only command checking the instance and prerequisites:
- Owned process/port/data identifiers, if any:

## Drive and observe

- Exact user-facing command or interaction sequence:
- Expected exit/output/visible result:
- Independent observation of the authoritative effect:
- Relevant failure input and expected refusal/recovery:

## Evidence

- Retained directory outside disposable state:
- Action, result, identity and environment records:
- External or simulated behavior still unverified:

## Cleanup

- Commands to remove only resources created by this run:
- Cleanup on failure or interruption:
- Check that evidence survives and disposable resources are gone:

## Maintenance

- Revisit when this journey, its interface, prerequisite or contract changes.
- Distinguish documentation drift, a harness gap and a product regression before editing expectations.
- Record the executed command, result and evidence location. Unexecuted instructions remain draft.

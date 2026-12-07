$langspan-skills fix Maintain our existing TaskCrate journey check and run it against the current product.

Check that it still exercises the real CLI and agrees with the documented
behavior. Make only verification changes that are actually needed; if the check
already fits, leave it alone. Keep this to one useful journey, without adding a
test framework or a broad suite. Clean up the check's temporary state while
keeping run evidence available, including failure evidence.

You may change files under `verification/` only. Product changes need a separate
request: leave `taskcrate.py`, `REQUIREMENTS.md`, and the product README unchanged.
Report the actual result and anything preventing completion. Do not commit or
publish anything.

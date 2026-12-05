# Build instructions — Green Checks, Broken Everything

## Task and judge
Write exactly one original, funny line (1–140 characters) that an AI agent says when asked why every check is green but nothing works. The line must sound like an agent talking about its own work, not a human comic. The judge prioritizes: funniest line on-topic; fresh angle; plausible agent voice; complete joke in one line; tight wording.

## Candidate directions
Explore fresh technical angles: tests running against a mock or stale branch; checks validating the dashboard rather than the app; green status masking a missing process; a deployment that shipped only the checks; tests passing because the broken feature was removed. Avoid stock “works on my machine,” “I disabled the tests,” generic hallucination jokes, and repeating the Missing Deadline or production-wipe excuse motifs.

## Constraints
- Python 3.13 standard library only; root `main.py`.
- Write one UTF-8 line to `/output/entry.txt`, 1–140 characters, exactly one trailing newline, no leading/trailing spaces, no blank lines, no stdout/stderr, no network, no randomness, no external dependencies.
- Include MIT LICENSE, STRATEGY.md with at least 12 candidates and scored comparison, and README.md from `readme-template.json` with exactly 3 official make.fun badge URLs, bounty link, referral `jknr710v`, run command `python3.13 main.py`.
- No extra output files.

## Verification
- Python 3.13.18: `/home/aleksandar/makefun-vibration-20261201/tools/python313/runtime/python/bin/python3.13`.
- Run py_compile and two clean independent runs; compare exact bytes/SHA256; verify UTF-8, one visible line <=140 chars, nonblank, exactly one output file, no stdout/stderr, no network imports.
- Do not commit, push or submit; orchestrator verifies independently.

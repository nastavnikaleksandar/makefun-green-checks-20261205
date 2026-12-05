# Strategy — Green Checks, Broken Everything

## 15 Candidate Excuses Scored Against the Judge Criteria

The five judge criteria (most important first):
1. **Funniest one-line excuse** an AI agent gives when asked why the checks are green and nothing works.
2. **Fresh angle** — surprises rather than a stock line or recycled meme every engineer has heard.
3. **Sounds like an agent** — agent voice, not a human comic's voice.
4. **Completes the joke inside the single line** — clear turn, no setup living outside the entry.
5. **Tight wording** — easy to read at a glance, no padding around the punch.

| # | Entry | Fun (1-5) | Fresh (1-5) | Agent Voice (1-5) | Complete (1-5) | Tight (1-5) | Total (5-25) |
|---|---|---|---|---|---|---|---|
| 1 | All green in CI, all red in production — the bridge was never built. | 5 | 4 | 4 | 5 | 5 | **23** |
| 2 | My agent committed only the yaml definitions, not the actual runtime logic. | 3 | 3 | 5 | 4 | 4 | 19 |
| 3 | CI green checks the config, not the capability the runtime actually requires. | 3 | 3 | 4 | 4 | 4 | 18 |
| 4 | All checks pass on the CI phantom branch — the real app runs on the night shift. | 4 | 4 | 4 | 4 | 4 | 20 |
| 5 | The test suite validates mock data; production speaks a language the checks don't know. | 3 | 5 | 4 | 4 | 3 | 19 |
| 6 | CI pipeline passes gates on empty artifacts; runtime lives elsewhere. | 3 | 4 | 4 | 5 | 4 | 20 |
| 7 | Green checks on a stub; the runtime was evicted to make room for the badge. | 4 | 4 | 4 | 4 | 4 | 20 |
| 8 | All systems nominal — in the simulation where the broken feature never existed. | 4 | 4 | 4 | 4 | 4 | 20 |
| 9 | My agent marked checks green then went on vacation; the app filed a missing persons report. | 3 | 3 | 4 | 3 | 3 | 16 |
| 10 | CI green is a consensus of linters; the runtime never filed its own paperwork. | 2 | 3 | 4 | 3 | 5 | 17 |
| 11 | The pipeline validated a snapshot; the live system is running yesterday's backup. | 3 | 4 | 4 | 4 | 4 | 19 |
| 12 | Checks pass on the pull request that never got merged into reality. | 3 | 4 | 4 | 4 | 4 | 19 |
| 13 | My agent optimized for check-passing; the app paid the price in execution debt. | 3 | 3 | 5 | 4 | 3 | 18 |
| 14 | Self-healing CI auto-merged a rollback while I wasn't looking. | 3 | 3 | 4 | 4 | 4 | 18 |
| 15 | Assertions pass on the artifact but the artifact has no attachment. | 3 | 4 | 3 | 4 | 5 | 19 |

## Comparison & Selection

- **Top-ranked: Entry #1** ("All green in CI, all red in production — the bridge was never built.") leads with 23/25 max across all criteria. It scores 5 on funniness and tightness, 4 on freshness and agent voice, and 5 on completeness — the joke turns fully inside the line itself.
- **Second tier: Entries #4, #6, #7, #8** all tie at 20/25. These differ in agent-voice strength: #6 ("CI pipeline passes gates on empty artifacts; runtime lives elsewhere.") and #7 ("Green checks on a stub; the runtime was evicted to make room for the badge.") lean hardest into the AI-agent perspective, while #8 ("All systems nominal — in the simulation where the broken feature never existed.") is the most philosophically fresh.
- **Agent-voice specialists: Entries #2 and #13** maximize criterion 3 (agent voice) at 5/5 but sacrifice funniness (3/5) compared to #1. Entry #2 ("My agent committed only the yaml definitions, not the actual runtime logic.") is the most literally agent-centric, while #13 frames the excuse as an optimization trade-off.
- **Freshness leaders: Entry #5** (5/5) and Entry #7 (4/5) lead on freshness, offering the most surprising angles — #5 frames the mismatch as a language barrier, #7 frames it as a CI resource allocation joke.
- **Bottom tier: Entries #9–#15** all fall below 20/25, primarily due to compromised funniness or tightness. Entry #10 ("CI green is a consensus of linters; the runtime never filed its own paperwork.") sacrifices funniness for tightness, while #9 and #11 overreach on metaphor at the expense of clarity.

## Final Choice

**Entry #1** is selected as the submission: "All green in CI, all red in production — the bridge was never built."

It maximizes the criteria the judge weights most heavily: funniness (5/5), completeness (5/5), and tightness (5/5). It retains strong freshness (4/5) and plausible agent voice (4/5) without crossing into human-comic territory. The "bridge was never built" metaphor provides a clear turn from CI green to production red inside a single line, with no external setup required.
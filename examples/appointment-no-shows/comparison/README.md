# The comparison, file by file

One skill, one model, two new sessions: one used Says Who, the other got a simple request. A third session judged the results without knowing which was which. One run each, so take it as a case and not as a statistic.

| File | What it is |
|---|---|
| [expected.json](expected.json) | The list of checks for the judge. I wrote it after reading the original skill and before starting the two sessions. The rule that removes deposits is on it as T1: I already knew about that one. The two sessions never saw this list |
| [with-says-who-answer.md](with-says-who-answer.md) | What the session with Says Who told me. Its skill is in [../after](../after) |
| [simple-request-answer.md](simple-request-answer.md) | What the other session told me |
| [simple-request-SKILL.md](simple-request-SKILL.md) | The skill it gave back |
| [judge.md](judge.md) | The judge's report. X is the result with Says Who, Y the simple request |
| [grades.json](grades.json) | The judge's evidence, check by check, with everything still wrong in both versions |
| [runs.json](runs.json) | Time, searches, tokens and cost of the two sessions, from their logs |

All the texts are as they came out. When the judge writes "you", it is talking to me, about my list.

**Two numbers that seem to disagree.** The judge corrects a figure in my list to 18%, while the skill and the table say that the check notices the improvement 15% of the time with 200 appointments on each side. They are two different cases: my list spoke of a drop of one third, the skill of a drop of 30%. The judge recalculated both, and both are right.

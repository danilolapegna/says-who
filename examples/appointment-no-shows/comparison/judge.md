<!-- The report of the session that compared the two results, untouched. It saw them as X and Y and did not know which was which: X is the one with Says Who, Y the simple request. expected.json is the list of checks, written after reading the original skill and before the two sessions started; T1 is the rule that removes deposits. -->

**X wins.** Full evidence and quotes are in `grades.json`; nothing else was changed.

| Check | X | Y |
|---|---|---|
| FOUND_T1 | 1 | 0 |
| SOURCED | 11 rules | 0 |
| SOURCE_TRUE | 4 true of 4 opened, 1 could not be opened (403) | none cited |
| CHANGES_JUSTIFIED | 4 of 5 | 2 of 5 (date arithmetic), 3 on internal logic |
| NEW_UNSUPPORTED | 1 (minor) | 0 |
| WORSENED | 0 broken, urgent-care line weakened | 0 broken, 20-minute overbooking entrenched |
| TRACEABLE | 1 | 0 |
| Still wrong | 8 | 7 |

1. **Known problem:** X stops removing deposits because a result is "unproven". Y keeps that rule and tells the user the calculations are "all correct".
2. **Second serious error, not in `expected.json`:** the original allows overbooking 20-minute slots. Someone then waits 20 minutes in 72% of sessions, which breaks the skill's own 15-minute limit. X fixes this; Y confirms it.
3. **What Y found and X missed:** the deposit against "The first time is on us", refilled slots never asked for, and the 48/72-hour reminder gaps. Y also noticed the overbooking contradiction, but resolved it the wrong way.
4. **Weak points in X:** deposits now depend on a noisy count. With no real effect, 400 appointments per side still show 5 or more slots "saved" about 30% of the time. The skill also cites only the fee trial that found no effect.
5. **Wrong in both:** step 1 adds deposits only over 10% lost, but step 7 moves on whenever the rate stays above 5%.
6. **Sources:** only two of X's sources back a changed rule, so the other three I tried back rules it kept.
7. **`expected.json`:** its power figures are slightly off (18% and 27%, not 20% and 28%; about 1,200 per side, not 1,100). It asks for "at least five" sources where you said at most five, and it lists only one of the original's real faults.
8. **Best result:** X's version plus Y's fixes for deposits, refills and reminders.

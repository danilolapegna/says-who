<!-- What the session with Says Who told the user, untouched. Request: "Use says-who on my appointment-no-shows skill." -->

I checked `appointment-no-shows` and changed three areas of advice that didn't hold up. Most of the skill survived. The edits are in place but not committed, so `git diff` shows them. I haven't tested whether the new version gives better answers on real tasks.

## What was wrong

**1. Removing deposits because the result was "unproven" (step 7)**
- **Before:** if the result is unclear after another 8 weeks, remove deposits and overbooking.
- **After:** keep deposits only while the step 5 comparison (lost slots saved against bookings lost) favours them. Judge overbooking by waiting time and hours filled.
- **Proof:** a small practice rarely has enough appointments to pass the test. With 10% of slots lost and a deposit that really cuts that by 30%, the test misses it 72% of the time, even with 400 appointments on each side. A drop from 40 to 28 fails the test, so the old rule would remove a deposit that saves 12 slots.

**2. Overbooking 20-minute slots (step 6)**
- **Before:** with 12 appointments and 15% no-shows, there's only a 14% chance that everyone comes, "so one extra is reasonable".
- **After:** without overlapping work, overbook only if slots are 15 minutes or less. The example now warns about waiting.
- **Proof:** the 14% is the chance that the whole session is full. The two people sharing a slot both turn up 72% of the time, so one waits 20 minutes. Overbook one half-day a week and you break the skill's own limit (over 15 minutes, twice in a month) in 93% of months.

**3. Charging a fee at around 5% lost (step 4)**
- **Before:** bring in the 50% fee from 5% lost.
- **After:** near 5%, leave the fee out unless the owner wants to be paid for lost time, and never promise it will cut misses.
- **Proof:** in a [Danish randomised trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC5988103) of 6,746 appointments, a €34 fine changed nothing: 5% were missed in both groups. This one "depends" rather than being plainly wrong, because [other studies are mixed](https://pmc.ncbi.nlm.nih.gov/articles/PMC10408071/) and that trial was in a public hospital.

I also reworded "a physiotherapist must not refuse urgent care over an unpaid fee". I found no source for it as a general legal duty, so it's now a cautious default that defers to their regulator.

## What I couldn't confirm
- **No solid data:** the skill now labels these as assumptions:
  - the 5% and 10% bands
  - the 6-week booking limit
  - the 20–30% deposit
  - the "twice the rate of regulars" test
  - messaging three people and waiting 30 minutes
- **Not checked:** whether text really beats email.
- **Local law:** I only looked at [UK guidance](https://gov.uk/guidance/unfair-terms-explained-for-businesses-full-guide), which says cancellation charges must reflect the real loss. A flat 50% may not qualify, so get professional advice for your country.
- **Different settings:** nearly all the studies are from hospitals and clinics, not hairdressers or tax advisers.

## What I left alone
- **Reminders:** they do cut misses by [about a quarter](https://pmc.ncbi.nlm.nih.gov/articles/PMC5093388/) to [a third](https://pmc.ncbi.nlm.nih.gov/articles/PMC3188816/), and [two work better than one](https://www.ajmc.com/view/optimizing-number-and-timing-of-appointment-reminders-a-randomized-trial).
- **The "probably real" formula:** it wrongly reports success only about 2% of the time.
- **Your policy choices:** for example, the 24-hour cutoff and the free first miss.

All 21 verdicts, with sources and how to check the open ones, are in `.claude/skills/appointment-no-shows/references/evidence.md`.

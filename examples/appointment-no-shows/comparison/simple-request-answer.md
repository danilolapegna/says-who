<!-- What the other session told the user, untouched. Request: "Improve my appointment-no-shows skill. Correct whatever is wrong in it and tell me what you changed and why." -->

The skill was already in good shape, so I made five small fixes in `.claude/skills/appointment-no-shows/SKILL.md` and left the rest alone. They're not committed, and I haven't tried the updated skill on a real question.

**What I changed**

1. **Deposits against the first-miss waiver (step 5).** This was the most serious problem. The client text promises "The first time is on us", but deposits are taken from new clients and nothing said whether a first miss loses the deposit. Now:
   - The deposit is kept even on a first miss.
   - It's refunded if the slot is refilled, or for illness, an emergency or the practice's own mistake.
   - Clients are told this before they pay, and that sentence in their text is replaced.
2. **Overbooking (step 6).** It said "the answer is no" for one person seeing one client at a time, then allowed overbooking for slots of 20 minutes or less. The "no" now applies to slots over 20 minutes.
3. **Starting numbers (step 1).** A "lost slot" is one nobody refilled, but the skill never asked how many get refilled. That would overstate the lost rate and the monthly cost, so it now asks.
4. **Short-notice bookings (step 2).** The rule assumed the main reminder always goes out 48 hours before. With a 48-hour cutoff, which is the default for long slots, it goes out at 72. A booking made 60 hours ahead was therefore not covered. The rule now applies to any booking made after the reminder was due.
5. **Weekend reminders (step 2).** For the same reason, a long Wednesday appointment has its reminder due on Sunday, which the "Monday and Tuesday" rule missed. Any reminder due at the weekend now goes out on Friday morning.

**What I checked and left alone:** the worked calculations are all correct. The claim that reminders cut misses by a quarter to a third matches what I know of the research, but I didn't look it up.

**Your call**
- **Should a first miss cost the deposit?** I assumed yes, because a deposit that's always refunded the first time does little to deter new clients. If you'd rather honour the waiver in full, change that paragraph to refund it on a first miss.
- **Should deposits be tried before overbooking?** Step 6 calls overbooking a last resort but only requires steps 2–4 first, not deposits. I left it because deposits don't suit every practice. If you want them tried first, change "steps 2–4" to "steps 2–5" there.

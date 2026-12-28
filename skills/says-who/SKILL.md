---
name: says-who
description: Improve an agent skill by checking what it takes for granted. Lists the rules that drive its decisions (thresholds, defaults, "always", "best practice"), finds the ones nobody ever checked, looks outside for data that would prove them wrong, changes only what the evidence changes and leaves a table with the proof for every rule. Use when asked to improve, review or fact-check a skill, when a skill gives confident but wrong results, after a model has written or rewritten a skill, or for questions such as "is this skill right?" and "where does this number come from?". Not for writing a skill from scratch, and not for spelling or layout alone.
---

# Says Who

A skill can be clear, tidy and wrong. If it says "stop after 15 clicks", the agent stops after 15 clicks, every time, and nothing inside the skill reveals that the number was a guess. Your own sense that a rule sounds right does not help: the rule was probably written from the same memory you are reading it with.

So do not judge the rules by reading them. Ask each one *says who?*, and look for the answer outside the skill and outside your memory.

## 1. Know what you are holding

- Read the whole skill, with its references, templates and scripts.
- Write in one sentence each: who uses it, what decision or output it produces, what a wrong result would cost.
- Keep a copy of the original outside the skill folder, so that everything can be undone, and tell the user where it is. If the folder is under version control and has no pending changes, that is enough. If the skill has uncommitted changes made by someone else, leave them intact and work around them.

## 2. List the rules that decide something

```bash
python3 scripts/claims.py list <skill folder>
```

Run it from the folder of this skill. It prints the lines with numbers, limits, absolutes, causes, comparisons and appeals to authority. It knows the English and Italian words for them: in another language it finds only digits and symbols, so go through the skill line by line. Then read the skill again for the rules it cannot see: the order of the steps, what a template asks for and what it leaves out, what the text treats as obvious.

For each line ask: **if this were false, which decision would change?** None: leave it out. In a long skill start from the decisions and find the line that governs each one. Note every copy of the same rule, because checklists, examples and scripts often repeat it.

## 3. Ask where each rule comes from

| It comes from | What to do |
|---|---|
| **A source** you can open | Open it. Does it say that, about the same kind of case? |
| **The user's own data** | Check the period and how many cases there are |
| **A choice**: taste, tone, a house rule, a limit someone decided | Leave it alone and record whose choice it is |
| **Nowhere you can point to** | Check it |

A choice can carry a false claim: "one message only, because a second one never works". Keep the choice, check the claim.

These are not sources: a reason written next to the number, the same rule repeated on many pages, a review the skill has already passed, the fact that it sounds right. A quick way to notice the last one: double the number, or halve it, and read the sentence again. If it sounds just as sensible, the sentence was convincing you, not the data.

## 4. Look for the data that would prove it wrong

Search for the contrary evidence, not for a confirmation: almost every rule has a page that repeats it. Start with the rules that would do the most damage, and go in this order.

1. **The user's own data**, when there is enough of it.
2. **A calculation.** When a rule is about samples, rates or small differences, work out what pure chance would produce before searching for anything.
3. **Primary sources**: systematic reviews, original studies, the official documentation of whoever runs the platform. Open the text. Note the date, what was measured, on whom, in which conditions.
4. **Everything else** is a hint, and is labelled as one.

One good review often settles several rules. If serious sources disagree, the verdict is "depends" and the skill should say on what.

## 5. Give every rule a verdict

| Verdict | Meaning | What happens in the skill |
|---|---|---|
| `confirmed` | The evidence says this, in the same conditions | The rule stays, with source and date |
| `wrong` | The evidence says something else | The rule changes |
| `depends` | True in some conditions, or serious sources disagree | The constant becomes a formula, a condition or a question to the user |
| `no data` | You looked and found nothing solid | The rule stays, labelled as an assumption in the skill itself, with a way to check it |
| `choice` | It is somebody's preference | Nothing |
| `not checked` | You did not get to it | Nothing, but it is written down |

Three limits keep the cure from being worse than the disease:

- Never replace an unsupported number with another unsupported number.
- Change the smallest amount of text that corrects the decision. A clear instruction must stay a clear instruction, not become a paragraph of caveats.
- Whatever was right stays as it was.

## 6. Prove each correction with a case that splits

Build one case in which the old rule and the new rule give **different answers**, and settle which one is right with something neither of them contains: a calculation, a published figure, something that has already happened. If you cannot find such a case, the correction changes no decision: undo it.

Then check your own work in two ways. Search the whole skill for leftover copies of the old rule. And look at the numbers you brought in yourself, because a correction can slip in a guess of its own:

```bash
python3 scripts/claims.py added <original> <improved skill>
```

Every line it prints needs a row in the table or a label that says it is a choice.

## 7. Hand over the evidence

Save the table as `references/evidence.md` in the improved skill, with these columns, and add a line in its `SKILL.md` saying that the sources are there. Whatever the language of the skill, keep in English the column names, the verdicts and the markers `calculation:` and `how to check:`, because the script looks for them:

```markdown
| Where | Rule | If wrong | Verdict | Proof | Change |
|---|---|---|---|---|---|
| SKILL.md:12 | stop a keyword after 15 clicks without orders | stops keywords that sell | wrong | calculation: at 6% conversion, 0.94^15 = 39.5% of good keywords have no orders after 15 clicks | stop after 3 / conversion rate clicks |
| SKILL.md:20 | at most twelve questions | nothing, it is a preference | choice | declared by the author | none |
| SKILL.md:31 | Tuesday is the best day to write | people wait for no reason | no data | how to check: compare replies by weekday over the last sends | labelled as an assumption |
```

```bash
python3 scripts/claims.py check <improved skill>/references/evidence.md
```

It must answer `OK`. It refuses a verdict without proof, a source without a date and an unchecked rule without a way to check it. It cannot tell whether a source really says what you wrote: that part is yours.

In your reply to the user put first the rules that were wrong: before, after, and the proof, in words they can dispute. Then what you could not check. Then what you left alone.

To find out whether the improved skill also works better on real tasks, read `references/testing-a-skill.md`.

## When something is missing

- **No web access**: calculations and the user's data still count. Everything else is `not checked`. Never fill the gap from memory.
- **The source is behind a paywall**: cite the abstract and say that it is the abstract, or find another source.
- **The rule belongs to law, health, safety or money at stake**: use only official or primary sources, and tell the user which points need a professional.
- **Facts that expire** (prices, limits, versions, laws): write the date you checked them next to the rule, and when to look again.
- **No Python**: fill in the table by hand and say that it was not checked by the script.

# Testing a skill

Three questions, from the cheapest to the most expensive. Write the cases before you change the skill: afterwards it is too easy to write the ones it passes.

## 1. Does it open when it should?

An agent decides whether to use a skill by reading its name and description. Write a handful of requests in the words a real person would use, half that should open the skill and half that are close but should not. Ask each one in a new session and note whether the skill was used.

If it stays closed when it should open, the description is missing the words people use. If it opens too often, say in the description what it is *not* for.

## 2. Does it find an error you planted?

Useful for any skill that reviews, checks or decides. Take a good input, put in one mistake whose right answer you know, and give it to the skill without saying so. Use an ordinary mistake, not an absurd one, and prepare a second input with no mistake at all: a skill that finds errors everywhere is as useless as one that finds none.

Write down the right answer, and where you took it from, before running the test.

## 3. Does the result change with and without it?

Take a real task with an answer you can verify. Run it twice in new sessions: once with the skill, once without. Then the same with the old version and the new one, if you are improving it.

- Decide beforehand what counts as right, in points a stranger could check.
- Let someone else judge, or another session that does not know which result came from which version.
- Repeat before you believe a small difference. The same request can come out differently twice: if one version passes 10 checks out of 12 and the other all 12, two equally good versions would show a gap that large about half the time (Fisher's exact test, p = 0.48).
- Look at the cases one by one. An average can hide a task that got worse.

If the result does not change, that is an answer too: the model already did it without help, and the skill costs reading time for nothing.

## What these tests do not tell you

They tell you whether a skill opens, notices and changes the result on the cases you wrote. They do not tell you that its rules are true. A skill can pass all three with a wrong number inside, if none of your cases touches that number.

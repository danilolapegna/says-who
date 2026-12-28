<p align="center">
  <img src="assets/hero-en.png" width="880" alt="Three rules from a skill, all written with the same confidence, are asked 'says who?'. The first, 'drop it after 15 clicks', was wrong and becomes '3 divided by the conversion rate'. The second is your choice. The third has no data behind it and is marked as an assumption.">
</p>

<p align="center">
  <img alt="Format: Agent Skills" src="https://img.shields.io/badge/format-Agent%20Skills-7a5f1c?labelColor=17191e">
  <img alt="Hosts: Claude Code, Codex, OpenCode" src="https://img.shields.io/badge/hosts-Claude%20Code%20%C2%B7%20Codex%20%C2%B7%20OpenCode-7a5f1c?labelColor=17191e">
  <img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-7a5f1c?labelColor=17191e">
</p>

# Says Who: check what your agent's skills take for granted

**"Drop a keyword after 15 clicks without a sale." The agent reads it, and obeys every time. Says who?**

If you use an AI agent such as Claude Code, Codex or OpenCode, sooner or later you give it some *skills*: pages of instructions that it opens when a certain job comes up, like managing ads, preparing a quote or reading a survey. More and more often another AI writes those pages, and they read very well. The weak spot is the rules inside them. Some come from a source. Others are just what the model happened to remember. On the page, they look exactly the same.

Says Who is a skill that improves other skills. It lists the rules a skill uses to make decisions, asks where each one comes from, looks outside for data that could prove it wrong, and corrects only what the data contradicts. You get the improved skill back, with a table that shows the proof for every rule, so that you can disagree.

Says Who is part of my research at [DL Frontier Lab](https://danilolapegna.com/en/lab).

[Italiano](README.it.md) · [Install it](#install) · [See a complete example](examples/appointment-no-shows)

## A sensible number that dropped good keywords

One of the skills I work with manages ads for books on Amazon. You pay for every click, so at some point you have to decide when a keyword is not worth it. The skill had an answer: 15 clicks and no orders, drop it. It sounded careful, and it had already passed two internal reviews.

Then I did the sum. Say 6 clicks in 100 end in an order, which was the rate I was working with. How often does a perfectly good keyword go without a single order, by pure bad luck?

<p align="center">
  <img src="assets/chance-en.png" width="880" alt="Curve of the chance that a good keyword gets no orders, with 6 clicks in 100 ending in an order: 40% after 15 clicks, 16% after 30, 5% after 50.">
</p>

With the 15-click rule, a good keyword had a 40% chance of being thrown away. After 50 clicks the chance goes down to 5%. No amount of rereading would have shown it, because the sentence was fine. It was the number that had never been checked.

The new rule is not a better guess. It is a formula, *3 divided by the conversion rate*, which statisticians know as the [rule of three](https://en.wikipedia.org/wiki/Rule_of_three_(statistics)): 50 clicks if 6% of clicks become orders, 30 if it is 10%. To get there I compared 29 outside sources with the data of my own campaigns, and other rules in the same skill turned out to have no source either.

## A correct rule that expired without a word

Another skill explains how to use AI models on Amazon's cloud while keeping the data in Europe. It said to use one region and forbid all the others. In May 2026 that was the careful choice. By November the newer models could only be reached through a European profile that spreads requests over several regions, and a policy written the way the skill said blocked every call.

Nothing in the skill had changed, and nothing had raised a warning. Today that fact carries a source, the date it was checked and the date to check it again.

These are two cases I ran into, not an experiment: they are the reason why this skill exists. What I measured [comes later](#what-i-measured).

## Why the model does not notice by itself

**It checks with the same memory it wrote with.** Ask a model whether its own rule is right and the rule sounds right, for the same reason it was written. The answer has to come from somewhere else: a published study, an official page, a calculation, your own data.

**A skill can agree with itself and still be wrong.** Many tools improve skills by looking for contradictions, vague instructions and missing steps. That is useful work, and it cannot see this problem. The authors of one of them, SkillAxe, say so plainly among the limits: a skill may "teach a fundamentally incorrect strategy while remaining internally self-consistent" ([SkillAxe, 2026](https://arxiv.org/abs/2606.10546)).

**A wrong rule does more damage inside a skill than in a chat.** In a chat you read the answer and can object. A skill is applied every time, by an agent that treats it as instructions. In SkillsBench, a study on 87 tasks, skills curated by people raised the success rate by 18 to 25 points on three agents, while skills written by the models for themselves lowered it by 8 to 12, below having no skill at all. Reading the runs, the authors found several causes, and one is this: "wrong assumptions become load-bearing" ([SkillsBench, 2026](https://arxiv.org/abs/2602.12670)). Another study looked at 125 cases in which a skill had broken a task, and in 46 of them the skill had led the agent to use a wrong method, value or policy ([Agent Skills Can Be Harmful, 2026](https://arxiv.org/abs/2608.11888)).

**There is a limit to this argument, and it is worth knowing.** A third study found that skills help mostly by giving a good procedure, and only rarely by adding facts ([Demystifying Agent Skills, 2026](https://arxiv.org/abs/2608.14036)). So there is no point in fact-checking every sentence. Says Who looks only at the rules that decide something.

## How it works

<p align="center">
  <img src="assets/method-en.png" width="880" alt="The path of one rule. 'Drop a keyword after 15 clicks with no orders' has no source, no data and nobody's choice behind it. At 6% conversion, a good keyword gets no orders in 15 clicks 40% of the time. The correction is 3 divided by the conversion rate, which gives 50 clicks. The case that splits: a good keyword at 20 clicks is dropped by the old rule and kept by the new one.">
</p>

1. **List the rules that decide something.** A small script finds the lines with numbers, limits, "always", "better than", "best practice". The agent then reads the skill for the rules without such words. If a rule could be false without changing any decision, it is left out.
2. **Ask each one: says who?** A rule can come from a source, from your data, from somebody's choice, or from nowhere. Choices are not touched: if you want at most eight questions in a survey, that is your business.
3. **Look for the data that would prove it wrong.** Not for a confirmation, because almost every rule has a web page that repeats it. First your own data, then a calculation, then original studies and official documentation, opened and read.
4. **Give a verdict.** Confirmed, wrong, depends, no data, choice, not checked. The last one matters: what was not checked is written down.
5. **Change as little as possible.** A constant that depends on something becomes a formula, a condition or a question. What was right stays as it was. An unsupported number is never replaced with another unsupported number.
6. **Prove it with a case that splits.** The agent builds a case in which the old rule and the new one give different answers, then settles it with something neither of them contains. If no such case exists, the correction changes nothing and is undone.
7. **Hand over the evidence.** The table stays with the skill, so whoever opens it in six months can see where each rule came from and when.

There is a quick test you can do yourself, on any rule. Double the number, or halve it, and read the sentence again: "drop a keyword after 30 clicks", "after 7". If it still sounds just as sensible, the sentence was convincing you, not the data.

## A complete example

I wanted to try it on something I had not prepared. So I asked a model to write a skill from memory, with no web access: how a small practice, say a hairdresser or a physiotherapist, can cut missed appointments. The result was good. It was careful, practical, and even had a formula to tell whether a change had worked. I did not plant any mistakes. Then I gave it to Says Who, in a new session that knew nothing about it.

It found advice that did not hold up. This was the worst:

> **Before:** "Give deposits and overbooking another 8 weeks, then remove them if still unproven."

It sounds like plain common sense: if you cannot show that something works, drop it. But the skill checks the result on 200 appointments, and that is too few. Suppose one appointment in ten is missed, and asking for a deposit really cuts that by 30%: the check fails to notice 85% of the time. Even with twice the appointments it fails 72% of the time, so most practices following the skill would have dropped a deposit that was working.

> **After:** "An unclear result isn't proof of failure [...] Keep deposits only while the comparison in step 5 favours them."

Here are five of the 21 rows in the table it left behind, one for each kind of answer:

| The skill said | Verdict | What turned up |
|---|---|---|
| With 20-minute slots, you can overbook | Wrong | With 15% no-shows, the two people sharing a slot both turn up 72% of the time, and one of them waits 20 minutes |
| From 5% of appointments lost, charge a fee | Depends | In a [randomised trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC5988103/) on 6,746 appointments, a fine of 34 euros changed nothing. Other studies are mixed |
| Reminders cut missed appointments by a quarter to a third | Confirmed | Two reviews of the studies found [25%](https://pmc.ncbi.nlm.nih.gov/articles/PMC5093388/) and [34%](https://pmc.ncbi.nlm.nih.gov/articles/PMC3188816/) |
| New clients cannot book more than 6 weeks ahead | No data | Long waits do go with more missed appointments, but nothing says six weeks. Now labelled as an assumption |
| The first missed appointment is forgiven | Choice | It is up to the practice. Left alone |

In the skill itself, five lines changed and one was added. Everything else stayed as it was.

You can read the skill [before](examples/appointment-no-shows/before/SKILL.md), [after](examples/appointment-no-shows/after/SKILL.md), and [the whole table](examples/appointment-no-shows/after/references/evidence.md).

## How to tell whether a skill works

Correct rules are half of the job. The other half is finding out whether the skill does its work, and three questions are enough to start, from the cheapest to the most expensive:

1. **Does it open when it should?** The agent decides by reading the name and the description. Write a few requests the way a person would say them, half that should open the skill and half that should not, and try each one in a new session.
2. **Does it find a mistake you planted?** Take good material, put in one error whose right answer you know, and say nothing. Then try it with no error at all: a skill that finds problems everywhere is as useless as one that finds none.
3. **Does the result change with and without it?** Same task, two new sessions, one with the skill and one without. Decide beforehand what counts as right, and let someone else judge. If nothing changes, the model could already do it, and the skill is only making it read more.

The short guide in [testing-a-skill.md](skills/says-who/references/testing-a-skill.md) explains how to run them without fooling yourself.

## What I measured

### One skill, with and without Says Who

I gave the skill about missed appointments to the same model, Claude Opus 5.6, in two new sessions that could both use the web. In one I asked to use Says Who. In the other I simply asked to correct whatever was wrong and tell me why. A third session, which did not know which was which, compared the two results and reopened the sources.

| | Simple request | With Says Who |
|---|---|---|
| The rule that throws away working deposits | Left in: "the worked calculations are all correct" | Found and corrected |
| The advice to overbook 20-minute slots | Kept and made clearer | Corrected |
| Rules with a source or a calculation behind them | 0 | 11 |
| Rules of the skill that contradict each other | 5 fixes | None noticed |
| Searches made and pages opened | 0 | 34 |
| Time and tokens | 1 minute, 22,000 | 4 minutes, 94,000 |

The simple request ended with a sentence that explains why this skill exists. About the effect of reminders, it wrote that the figure "matches what I know of the research, but I didn't look it up".

The judge managed to open four of the five sources it picked, and all four said what the table claims. It also found something that Says Who had missed: for example, the skill asks new clients for a deposit and tells them that "the first time is on us", without saying what happens to the deposit. Says Who looks outside the skill, so it can overlook a clash inside it. An ordinary review is better placed to see that: ask for both.

### The same method, in the skill I use on my own

I added this method to the skill I use to improve the others, and compared the old and the new version on the same cases. I wrote the cases and the right answers before touching the skill. The judge did not know which version was which.

| Case | Without the method | With the method |
|---|---|---|
| My Amazon ads skill, 11 rules I already knew were wrong | 6 corrected | 9 corrected |
| Two short skills, one planted mistake each | 2 corrected, outside evidence for one, in part | 2 corrected, outside evidence for both |
| A healthy skill, to see whether it gets worse | Not worse | Not worse |
| A longer skill, 8 planted mistakes (judged by me, not blind) | 8 corrected | 8 corrected |

So a strong model already catches the famous mistakes by itself. The method helps with the ones that sound reasonable, and it leaves the proof behind.

**How much to trust this.** Every case ran once per version, so luck has its part: a gap like 9 against 6 can come up by chance about one time in three (Fisher's exact test, p = 0.36). On the ads skill, the new version also let in four claims with no source of its own, against two. That is why the script now has a command that shows every number a correction brought in. I ran these tests on Claude Code only. In Codex and OpenCode I checked that the skill is found once installed, not how well it works.

## Install

Copy the skill folder where your agent looks for skills:

| Agent | In one project | In all your projects |
|---|---|---|
| Claude Code | `.claude/skills/` | `~/.claude/skills/` |
| Codex | `.agents/skills/` | `~/.agents/skills/` |
| OpenCode | `.opencode/skills/` | `~/.config/opencode/skills/` |

```bash
git clone https://github.com/danilolapegna/says-who
mkdir -p .claude/skills && cp -r says-who/skills/says-who .claude/skills/
```

If you have never used a terminal, you can ask the agent itself: "install the skill in this folder", and give it the folder you downloaded.

Then open a new session, in a project that has at least one skill, and ask:

> Use says-who on my appointment-no-shows skill.

It needs web access to look for sources, and Python 3 for the script. Without the web it still does the calculations and marks the rest as not checked.

## Limits, stated plainly

- **It reduces unsupported rules, it does not certify a skill.** A source can be wrong, old, or about a different case, and the agent can misread it. That is why you get the table: open the links that matter to you.
- **The script checks that a proof is there, not that it is true.**
- **It costs time and tokens**, because it reads sources instead of remembering: in the example above, about four times as much as a simple request. It is worth it for skills that decide something, not for one that renames files.
- **It does not look for contradictions between rules.** Ask for an ordinary review as well.
- **Plenty of rules have no good data behind them.** In that case the honest answer is "assumption, and here is how to check it", and the rule stays.
- **For law, health and money, a table is not a professional.** The skill says which points need one.

## Close relatives

Other people are working on nearby problems, and depending on yours they may suit you better. [load-bearing](https://github.com/danshapiro/skill-load-bearing) checks the assumptions behind a coding plan before you build it. [skill-writer](https://github.com/getsentry/skills) by Sentry collects sources while you write a new skill. [Touchstone](https://github.com/devdacian/touchstone) improves skills with repeated reviews by models from different families. [SkillOpt](https://github.com/microsoft/SkillOpt) by Microsoft optimises a skill automatically when you have tasks with a score. Anthropic's [skill-creator](https://github.com/anthropics/skills) helps you write one and compare versions, and it is a good place to start if you have none yet.

## License

MIT · Danilo Lapegna

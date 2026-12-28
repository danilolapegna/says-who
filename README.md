<p align="center">
  <img src="assets/hero-en.png" width="880" alt="Three rules from a skill, all written with the same confidence, are asked 'says who?'. The first, 'drop it after 15 clicks', was wrong and becomes '3 divided by the conversion rate'. The second is your choice. The third has no data behind it and is marked as an assumption.">
</p>

<p align="center">
  <img alt="Format: Agent Skills" src="https://img.shields.io/badge/format-Agent%20Skills-7a5f1c?labelColor=17191e">
  <img alt="Hosts: Claude Code, Codex, OpenCode" src="https://img.shields.io/badge/hosts-Claude%20Code%20%C2%B7%20Codex%20%C2%B7%20OpenCode-7a5f1c?labelColor=17191e">
  <img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-7a5f1c?labelColor=17191e">
</p>

# Says Who: check what your agent's skills take for granted

**"Drop an ad keyword after 15 clicks without a sale." The agent reads it, and obeys every time. Says who?**

If you use an AI agent, one of those programs that do jobs for you on your computer, such as Claude Code, Codex or OpenCode, sooner or later you give it some *skills*: pages of instructions that it opens when a certain job comes up, like managing ads, preparing a quote or reading a survey. More and more often another AI writes those pages, and they read very well. The weak spot is the rules inside them. Some come from a source. Others are just what the AI that wrote them happened to remember. On the page, they look exactly the same.

Says Who is a skill that improves other skills. It lists the rules a skill uses to make decisions, asks where each one comes from, and looks outside for data that could prove it wrong. Then it corrects the rules that do not hold up, and labels as assumptions the ones it found no evidence for. You get the improved skill back, with a table showing the evidence for each rule, or saying that there is none, so you can judge for yourself.

It works on skills you already have. If you have none yet, you can [try it on the one in the example](#install-it-and-try-it).

Says Who is part of my research at [DL Frontier Lab](https://danilolapegna.com/en/lab).

[Italiano](README.it.md) · [Install it and try it](#install-it-and-try-it) · [See a complete example](examples/appointment-no-shows)

## A sensible number that dropped good keywords

One of the skills I work with manages ads for books on Amazon. You choose the search words that make your ad appear, the *keywords*, and you pay for every click, so at some point you have to decide when a keyword is not worth it. The skill had an answer: 15 clicks and no orders, drop it. It sounded careful, and two full reviews of the skill had let it through.

Then I did the maths. Say 6 clicks in 100 end in an order, which was the rate I was working with. How often does a perfectly good keyword go without a single order, by pure bad luck?

<p align="center">
  <img src="assets/chance-en.png" width="880" alt="Curve of the chance that a good keyword gets no orders, with 6 clicks in 100 ending in an order: 40% after 15 clicks, 16% after 30, 5% after 50.">
</p>

With the 15-click rule, a good keyword had a 40% chance of being thrown away. After 50 clicks the chance goes down to 5%. Rereading the skill would not have shown it, because the sentence was fine. It was the number that had never been checked.

The new rule is a formula instead of a fixed number: 3 divided by the conversion rate, which is the share of clicks that end in an order. With 6 orders in 100 clicks it gives 3 ÷ 0.06, so 50 clicks. With 10 in 100, it gives 30. Statisticians call it the [rule of three](https://en.wikipedia.org/wiki/Rule_of_three_(statistics)). It still drops a good keyword 5% of the time. That 5% is a choice, and you can make a different one: 3 becomes 4.6 if you accept only 1%.

## A correct rule that quietly went out of date

Another skill explains how to use AI models on Amazon's servers while keeping the data in Europe. It told the agent to use the servers in one place and block all the others. In May 2026 that was the careful choice. By November the newer models only worked by sharing the requests among several European locations, so anyone who followed the skill had every request refused. Nobody had changed a word in it, and nothing had raised a warning. Today that rule carries its source, the date it was checked and the date to check it again.

These two cases are why I made this skill, not proof that it works. What I measured [comes later](#what-i-measured).

## Why the model does not notice by itself

**It checks with the same memory it wrote with.** Ask a model whether its own rule is right and the rule sounds right, for the same reason it was written. The answer has to come from somewhere else: a published study, an official page, a calculation, your own data.

**A skill can agree with itself and still be wrong.** Many tools improve skills by looking for contradictions, vague instructions and missing steps. That is useful work, and it cannot see this problem. The authors of one of them, SkillAxe, say so plainly among the limits: a skill may "teach a fundamentally incorrect strategy while remaining internally self-consistent" ([SkillAxe, 2026](https://arxiv.org/abs/2606.10546)).

**A wrong rule does more damage inside a skill than in a chat.** In a chat you read the answer and can object. A skill is applied every time, by an agent that treats it as instructions. In SkillsBench, a study on 87 tasks, skills curated by people raised the success rate of three agents by 18 to 25 points. Skills that the models had written for themselves lowered it by 8 to 12, below having no skill at all. The authors found several causes, and one is this: "wrong assumptions become load-bearing", which means that the rest of the work ends up resting on them ([SkillsBench, 2026](https://arxiv.org/abs/2602.12670)).

## How it works

<p align="center">
  <img src="assets/method-en.png" width="880" alt="The path of one rule. 'Drop a keyword after 15 clicks with no orders' has no source and no data, and nobody chose it. At 6% conversion, a good keyword gets no orders in 15 clicks 40% of the time. The correction is 3 divided by the conversion rate, which gives 50 clicks. The deciding case: a good keyword at 20 clicks is dropped by the old rule and kept by the new one.">
</p>

1. **List the rules that decide something.** A small program that comes with the skill finds the lines with numbers, limits, "always", "better than", "best practice", in English and Italian. In other languages it sees little more than the digits. The agent then reads the skill for the rules without such words. If a rule could be false without changing any decision, it is left out.
2. **Ask each one: says who?** A rule can come from a source, from your data, from somebody's choice, or from nowhere. Choices are not touched: if you want at most eight questions in a survey, that is your business.
3. **Look for the data that would prove it wrong.** Not for a confirmation, because almost every rule has a web page that repeats it. First your own data, then a calculation, then original studies and official documentation. The agent has to open them, and if it could read only the summary the table says so.
4. **Give a verdict.** Confirmed, wrong, depends, no data, choice, not checked. The last one matters: what was not checked is written down.
5. **Change as little as possible.** A fixed number that depends on something becomes a formula, a condition or a question. What was right stays as it was. The agent is told never to swap one unsupported number for another, and the program lists every changed line that contains a new number, so you can check.
6. **Test it on a case where the two rules disagree.** The agent builds a case in which the old rule and the new one give different answers, then settles it with something neither of them contains. If no such case exists, the correction changes nothing and is undone.
7. **Hand over the evidence.** The table stays with the skill, so whoever opens it in six months can see where each rule came from and when.

There is a quick test you can do yourself, on any rule. Double the number, or halve it, and read the sentence again: "drop a keyword after 30 clicks", "after 7". If it still sounds just as sensible, the sentence was convincing you, not the data.

## A complete example

I wanted to try it on something I had not prepared. So I asked a model to write a skill from memory, with no web access: how a small practice, say a hairdresser or a physiotherapist, can cut missed appointments. The result was good. It was careful, practical, and even had a formula to tell whether a change had worked. I did not plant any mistakes. Then I gave it to Says Who, in a new chat that knew nothing about it.

It found advice that did not hold up. This was the worst:

> **Before:** "If the result is unclear, keep reminders, since they cost little. Give deposits and overbooking another 8 weeks, then remove them if still unproven."

It sounds like plain common sense: if you cannot show that something works, drop it. But the skill checks the result on 200 appointments before the change and 200 after, and that is too few. Suppose one appointment in ten is lost, and asking for a deposit really cuts that by 30%. The check misses the improvement 85% of the time. With twice the appointments it still misses it 72% of the time, so a practice in that situation would usually drop a deposit that was working.

> **After:** "An unclear result isn't proof of failure: [...] Keep reminders, since they cost little. Keep deposits only while the comparison in step 5 favours them."

Step 5 compares the appointments saved with the bookings lost because of the deposit.

The table it left behind has 21 rows: 3 rules or examples wrong, 3 that depend on something, 5 confirmed, 7 with no solid data either way, 2 choices and 1 not checked. Here are five of them. The agent makes mistakes too: of the 7 without data it should have marked every one as an assumption in the skill, and it forgot the exact timing of the reminders.

| The skill said | Verdict | What turned up |
|---|---|---|
| As a last resort, you can book two clients at the same time if appointments last 20 minutes or less | Wrong | If 15% of clients do not turn up, those two both arrive 72% of the time, and one of them waits 20 minutes. The skill itself allows 15 |
| From 5% of appointments lost, charge a fee | Depends | In a [study that chose at random who risked a fine](https://pmc.ncbi.nlm.nih.gov/articles/PMC5988103/), at a clinic where 5% of appointments were already being missed, 34 euros changed nothing. But only one fine in five was ever paid, and other studies are mixed |
| Reminders cut missed appointments by a quarter to a third | Confirmed | Two reviews of the studies found [25%](https://pmc.ncbi.nlm.nih.gov/articles/PMC5093388/) and [34%](https://pmc.ncbi.nlm.nih.gov/articles/PMC3188816/) |
| New clients cannot book more than 6 weeks ahead | No data | Long waits do go with more missed appointments, but nothing says six weeks. Now labelled as an assumption |
| The first missed appointment is forgiven | Choice | It is up to the practice. Left alone |

In the skill itself, five lines changed and one was added. Everything else stayed as it was.

You can read the skill [before](examples/appointment-no-shows/before/SKILL.md) and [after](examples/appointment-no-shows/after/SKILL.md), and [the whole table](examples/appointment-no-shows/after/references/evidence.md).

## What I measured

### The same skill, with and without Says Who

I gave the skill about missed appointments to the same model, Claude Opus 5.6, in two new chats that could both use the web. In one I asked to use Says Who. In the other I simply asked to correct whatever was wrong and tell me why. A third chat acted as judge, without knowing which result was which. It had a list of checks that I had written before starting, and the rule about deposits was on it, because I had already noticed that one.

| | Simple request | With Says Who |
|---|---|---|
| The rule that drops working deposits | Left in: "the worked calculations are all correct" | Found and corrected |
| Booking two clients together in 20-minute appointments | Kept and made clearer | Corrected, but an earlier sentence still says never to do it |
| Verdicts backed by a source or a calculation (the simple request was not asked for them) | 0 | 11 of 21 |
| Gaps and clashes inside the skill, such as a deposit asked of people who are told "the first time is on us" | 4 fixed | None |
| New claims without support | 0 | 1 |
| Things still wrong at the end | 7 | 8 |
| Searches made and pages opened | 0 | 34 |
| Time | 1 minute | 4 minutes |

The judge preferred the result with Says Who because of the first two rows, two serious mistakes. It was not a clean win. Says Who looks outside the skill, so it missed the clashes inside it. The simple request found four, and one escaped both. Its correction on deposits also leaves the decision to a count that depends a lot on chance, without saying so. And on fees the improved skill quotes only the study where they did nothing. The judge's advice was to combine the two, and it is mine as well: **ask for an ordinary review too.**

The judge also tried to reopen five of the sources. Four said what the table claims, and the fifth could not be opened.

About the effect of reminders, the simple request ended like this: the figure "matches what I know of the research, but I didn't look it up". That sentence explains why this skill exists.

[What each chat answered, the judge's full report and the list of checks](examples/appointment-no-shows/comparison) are in the example, as they came out.

### Before this, on other skills

I first compared results with and without the method on five other skills. On my Amazon ads skill, which had 11 rules I knew were wrong, it corrected 9, against 6 without. On the other four, written for the test, the two came out level or nearly so: a strong model already finds many mistakes by itself. One of those four I judged myself, knowing which version was which. Each test ran once per version, and a gap like 9 against 6 would come up about one time in three even between two equally good versions. So these numbers cannot tell you how much the method adds. The files of these tests are not in this repository. What you do get, every time, is a table you can check.

All the tests ran on Claude Code. In Codex and OpenCode I checked that the skill is found once installed, not how well it works.

## Install it and try it

**If you do not use a terminal.**

1. On the [main page of the project](https://github.com/danilolapegna/says-who) press the green *Code* button, then *Download ZIP*.
2. Extract the file: double-click it on a Mac, right-click and *Extract all* on Windows. You get a folder called `says-who-main`.
3. Open your agent on the folder of a project. Most agents ask you to choose a folder when you start a new chat, and to try things out an empty one is fine.
4. Write this, with the place where you put the folder:

> In Downloads there is a folder called says-who-main. Install the skill skills/says-who in this project. Then install examples/appointment-no-shows/before as well, with the name appointment-no-shows.

The second skill is the one in the example, so that you have something to try it on. If you have your own, leave it out. To see whether it worked, open a new chat in the same folder and ask "which skills do you have in this project?".

**If you use a terminal.** These lines are for Claude Code, from the folder of your project. The last one brings in the example skill, and you can skip it if you have your own:

```bash
git clone https://github.com/danilolapegna/says-who
mkdir -p .claude/skills
cp -r says-who/skills/says-who .claude/skills/
cp -r says-who/examples/appointment-no-shows/before .claude/skills/appointment-no-shows
```

The other agents work in the same way, with a different folder:

| Agent | In one project | In all your projects |
|---|---|---|
| Claude Code | `.claude/skills/` | `~/.claude/skills/` |
| Codex | `.agents/skills/` | `~/.agents/skills/` |
| OpenCode | `.opencode/skills/` | `~/.config/opencode/skills/` |

**Then** open a new chat in that project and ask:

> Use says-who on my appointment-no-shows skill.

**What it needs.** Web access to look for sources, and Python 3, which is free, to run the small program. Without the web it still does the calculations and marks the rest as not checked. Without Python the agent does that part by hand.

**What happens to your skill.** Says Who edits it directly. The agent is told to keep a copy of the original first and to tell you where it is, but if the skill matters to you, copy its folder yourself before you start.

**What it costs.** Agents count what they read and write in *tokens*, which are pieces of words, and your plan or your bill depends on how many you use. The example took about 94,000 of them, against 22,000 for the simple request, without counting the text it read again at each step, which costs much less. At pay-as-you-go prices, everything included, that was about 1.30 dollars against 0.30. With a subscription you pay nothing more as long as you stay within its limits. A longer skill costs more, so keep it for skills that decide something, not for one that renames files.

## Limits

- **It reduces unsupported rules, it does not certify a skill.** A source can be wrong, old, or about a different case, and the agent can misread it. That is why you get the table: open the links that matter to you.
- **The program checks that the evidence is listed, not that it is right.**
- **It can bring in unsupported claims of its own.** On the Amazon ads skill it let in four, against two without the method. That is why the program now lists the changed lines with new numbers.
- **Plenty of rules have no good data behind them.** In that case the honest answer is "this is an assumption, and here is how to check it", and the rule stays.
- **Correct rules do not make a skill good.** One study found that skills help mostly by giving a good procedure, and only rarely by adding facts ([Demystifying Agent Skills, 2026](https://arxiv.org/abs/2608.14036)). To find out whether yours does its job there is a short guide, [Testing a skill](skills/says-who/references/testing-a-skill.md). It explains how to check three things: that it opens when it should, that it finds a mistake you planted, and that the result is worse without it.
- **For law, health and money, a table is not a professional.** The skill says which points need one.

## Close relatives

Other tools tackle similar problems, and one of them may suit you better. [load-bearing](https://github.com/danshapiro/skill-load-bearing) checks the assumptions behind a coding plan before you build it. [skill-writer](https://github.com/getsentry/skills) by Sentry collects sources while you write a new skill. [Touchstone](https://github.com/devdacian/touchstone) improves skills with repeated reviews by different models. Anthropic's [skill-creator](https://github.com/anthropics/skills) helps you write one and compare versions, and it is a good place to start if you have none yet.

## License

MIT · Danilo Lapegna

# Week 2 Lab — A Mock Examination

> Part I · Elements of Programming · covers Weeks 1 and 2, as Exam 1 does

Exam 1 is next week. This lab is a rehearsal of it: the same form, the same
rules, the same time, and the same system, the online judge. It has no
grade. Its problems are new, and none of them will be in Exam 1.

You learn two things today: how much you can do alone in 90 minutes, and
where your points go when you lose them.

---

## Plan

| Time | What you do |
|---|---|
| 10 minutes | Read the rules and the advice below, and log in to the online judge |
| 90 minutes | Part 1: the mock examination, alone |
| 10 minutes | Break |
| 40 minutes | Part 2: after the examination, in pairs |

## Before the lab

- Solve problems 1–10 of the [Week 1](../../week01/practice/README.md) and
  the [Week 2](../practice/README.md) practice problems. They are the
  minimum for Problems 1 and 2 of an examination.
- Do not open problems 17–20 of Week 2 before the lab. They are the
  problems of the mock examination.

---

## The rules of an examination

An examination has four problems, one of each level, and lasts 90 minutes.

| Problem | Level | Points | Time to plan for |
|---|---|---|---|
| 1 | Fundamental | 2 | 10 minutes |
| 2 | Standard | 2 | 15 minutes |
| 3 | Intermediate | 3 | 25 minutes |
| 4 | Challenging | 3 | 30 minutes |
| | reading and checking | | 10 minutes |

- **Not every problem asks for a new function.** In every examination, at
  least one problem gives you code to judge, or asks for tests: you repair
  a given function, you find an argument for which it is wrong, or you
  write the tests of a function that you do not see. Today's four problems
  are not of these kinds. Problems 5, 10, and 21 of the Week 2 practice
  problems are.
- **Tests decide the score.** The online judge runs the hidden tests of a
  problem. They come in four groups: basic (20% of the points), general
  (30%), edge (30%), and advanced (20%). Every test counts: a solution that
  passes half of the tests of a group receives half of the points of that
  group.
- **A restriction is part of the problem.** A solution that breaks one
  receives no points for that problem, even if its results are correct.
- **A function returns its result.** It prints nothing, unless the problem
  asks for output. The type of a result matters: `4` and `4.0` are different
  results, and so are `True` and `"True"`.
- **You work alone.** The use of generative AI tools is prohibited during
  examinations.
- **Closed book, no network.** During an examination you may not open
  anything to look things up: no lecture notes, no books, no files of your
  own, and no websites. The computers are cut off from outside networks, so
  you cannot search either.

Part 1 of this lab has the same rules, with one difference: the network is
not cut off. The lab uses an honour system: you keep the rules yourself.
Open nothing, not even the course website. Do not search, and do not use
AI. Only a score that you earn under the rules tells you what to expect in
Exam 1.

## How to use the 90 minutes

1. **Read all four problems first** (5 minutes). Mark the restrictions.
   Decide the order: Problems 1 and 2 first, because they are 4 points that
   you can be sure of.
2. **For each problem, read the examples before you write.** An example
   often answers a question that the statement leaves you with.
3. **Run the examples, then think of the edges.** Before you submit a
   solution, ask: what about zero, equal values, and the two ends of a
   range? The edge group is 30% of the points.
4. **In Problem 3, plan before you write.** Name the helper functions first.
   A helper with one job is easier to get right than one long function.
5. **In Problem 4, write the ordinary case first.** A solution that is
   right for ordinary arguments earns the basic and the general group. Then
   repair the special cases one at a time.
6. **Keep the last 10 minutes.** Read every restriction again. Look for a
   `print` where a `return` belongs. Run the examples of all four problems
   once more.

---

## Part 1 — The mock examination (90 minutes)

Work alone, with nothing open and without AI. Stop after 90 minutes, also
when you are not finished.

| Problem | Level | Points |
|---|---|---|
| 1. The Surface of a Box | Fundamental | 2 |
| 2. Which Time Is Earlier? | Standard | 2 |
| 3. The Order of Three Digits | Intermediate | 3 |
| 4. Two Circles | Challenging | 3 |

The mock examination takes place on the online judge, the system of the
examinations. How to log in and how to submit a solution is shown at the
start of the lab. The judge runs the hidden tests and gives your solution a
score.

When the time is over, write your result down: the score that the judge
gives you for each problem, and the minutes that you used.

| Problem | Points | Your score | Minutes you used |
|---|---|---|---|
| 1 | 2 | | |
| 2 | 2 | | |
| 3 | 3 | | |
| 4 | 3 | | |
| Total | 10 | | |

---

## Part 2 — After the examination (40 minutes)

The rules of the examination end here: you may talk, and you may open the
lecture notes and the course website. Work with a partner. One of you types
and the other reads along and asks questions; change places after every
step.

The four problems are also problems 17 to 20 of the
[Week 2 practice problems](../practice/README.md). On the
[course website](https://htchen.github.io/I2P_2027/week02/practice/), copy
your solution of a problem into the page of that problem. **Check with the
hidden tests** shows your score for the problem and the tests that failed.

**Step 1. Where did the points go? (10 minutes)** For every test that
failed, find the reason together, and give it one of four letters.

| Letter | Reason | What helps |
|---|---|---|
| K | I did not know how to solve it | the lecture note of that week, then the practice problems of that level |
| M | I knew how, but I made a mistake | say exactly which mistake: a wrong operator, a missing case, a wrong order of the cases |
| T | I ran out of time | more practice problems with a clock next to you |
| R | I did not read exactly: a restriction, a type, `print` for `return` | the checks of the last 10 minutes |

**Step 2. Repair one problem together (15 minutes).** Take the problem on
which both of you lost points. The one who lost fewer points explains, and
the other one types. Check with the hidden tests until all of them pass.

**Step 3. Compare two correct solutions (10 minutes).** Take a problem that
both of you solved, best of all Problem 3, and put the two solutions next
to each other. The tests gave both the same score. Which one would you
rather read in a month? Say why: the names, the helper functions, the order
of the cases.

**Step 4. One sentence for next week (5 minutes).** Write down one thing
that you will do differently in Exam 1.

---

## What your score tells you

| Score | What to do before Exam 1 |
|---|---|
| 8 to 10 | You are ready. Solve the Challenging problems of Weeks 1 and 2. |
| 4 to 7 | Problems 1 and 2 work. Solve problems 11–14 of Weeks 1 and 2, with a clock. |
| below 4 | Solve problems 1–10 of both weeks again, from the empty starters, and ask a teaching assistant about every problem that stops you. |

The four problems stay on the website. Solve the ones that you did not
finish, without a clock.

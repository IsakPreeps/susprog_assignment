# My view on clean code: *a title of your own*

<!--
The template for your report in Assignment 3: copy it to report.md in the root of your repo and write there, never
in this file. Keep the headings. Replace each comment with your text.

You write the report as you go: most exercises end with a step "Your findings on ..." that tells you which chapter
to add a few lines to. Bullets are fine while you work; rewrite them into prose before you hand in.

Every claim about your own work needs evidence that only you have: a commit (its SHA, linked), a line of code, a
number you measured, a mistake you made. A general definition without an example of your own does not count.

doc/writing-the-report.md explains what each part should contain, and how it is graded.
-->

- **Name:** *Isak Larsson*
- **Email:** *isak.larsson0032@stud.hkr.se*
- **Education program:** *Datasystemutvecklingsprogrammet*
- **Group in Assignment 2:** *the group, and a link to its repo*
- **Video:** *link to your video, 5 to 7 minutes*

## 1 What I think clean code is, version 1

What I would say makes code easy or hard to read is naming of variables, methods and classes. It is much easier to follow a program when everything is well named. As we've learned in previous courses it's also imporant for testing to have your code loosely coupled. This means not having a lot of dependencies to function. Hard-coding can also impact the difficulty in modifying the code down the road. 
<!--
Replace this comment with one to three paragraphs: what makes code easy or hard to read, test and change, in your
own words, from the code you have met so far.

Written at the end of exercise 03, before the course has said much about clean code, and committed then. Do not
change the text afterwards: chapter 11 compares with it, and the commit shows when it was written.
-->

## 2 The project and its tools

<!--
How a Python project is set up in the course, and the tools that keep it in order: uv, poe, ruff, pytest, coverage.
Which helped you, which got in your way, and which would you keep in your next project?
-->
- uv, poe and ruff are all new concepts to me. We have previously written tests and used markdown files to create tables etc.
- These tools are a lot to undersantd, but will most certainly be of help, as I've already had ruff fix an issue.

### What I did

### An open question

### What I think now

## 3 Unit tests

<!-- Writing tests: what to test, arrange-act-assert, fixtures, parametrize, coverage and what it does not show. -->

### What I did
In this exercise I wrote tests to cover the entire Pig game. I read the rules for the game and wrote tests to make sure the code followed the rules with commits regularly made to track the process. When finished, the whole file had 100% coverage, done in commit: [dd3bf28](https://github.com/IsakPreeps/susprog_assignment/commit/dd3bf2853e0c076f4ff0261a2c30fa2ca6aae98b). However even with 100% coverage, a bug still existed in the code that had to be corrected.
### An open question
 __What does 100 % coverage tell you, and what does it not? Is a low coverage more or less informative than a high?__

My answer as of right now is that 100% coverage tells you that all areas of the code have been tested, but only in the way you have specified. It's important to consider edge cases, and subtle bugs can still slip through.


### What I think now
This is familiar as we have in previous projects made use of unit tests. This exercise has also made it more clear on how useful tests are. Especially when  it comes to future refactoring or modification of a program. Seeing that a 100% covered file still had the possibility to have bugs showed the importance of writing good tests.

The 100% coverage tells you that all the lines have been tested, not that bugs cannot still exist inside the code. 
## 4 TDD

<!-- Test-driven development: red, green, refactor, and what it did to your code and the way you worked. -->

### What I did

### An open question

### What I think now

## 5 Code that is hard to test

<!--
Code that was not written to be tested: what made it hard (input, output, randomness, time, globals),
characterisation tests, seams, test doubles and monkeypatch.
-->

### What I did

### An open question

### What I think now

## 6 Clean code

<!-- Names, functions, structure, smells and refactorings: the code you made cleaner, and the rules you broke. -->

### What I did

### An open question

### What I think now

## 7 Metrics

<!-- The numbers from ruff, radon, complexipy and coverage: what they showed, and what they did not. -->

### What I did

### An open question

### What I think now

## 8 Teamwork in Assignment 2

<!--
What you saw of your own and your group's work: what was hard or a challenge, in the code and between you, and a
part of your own work you are pleased with. From your diary and the group's history.
-->

## 9 My own refactoring

<!--
A small refactoring of your own, in this repo: the code before, the tests you put around it first, the steps, and
the code after, measured before and after. Link the commits, and the tags before and after.
-->

## 10 The whole quiz

<!--
For grade 4 and 5: the rest of the quiz after chapter 9, under test and refactored, both bugs fixed test first,
measured before and after. If you aim for grade 3, write "Not done." here.
-->

## 11 What I think clean code is, version 2

<!--
Written last. What you think clean code is now, set next to version 1: what changed, what did not, and why. Point to
the chapters that changed your mind.
-->

## 12 References

<!-- The sources you refer to in the text: at least one from the course and one from outside it. -->

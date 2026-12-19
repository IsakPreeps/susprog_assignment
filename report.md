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

Where did the tests decide the design: the names, the parameters, the split into HoldAt and play_turn?

- The names of the tests explain the behaviour that is expected from the game. The dice, limits and player names are there to be able to simulate the game and see that it behaved as intended

Was any step too big, so that you were red for long? What did you do?

- I do not think any one step was too big, however there were some tests that were fast and easy, where as some took a longer time to make pass

How did it feel to write the test first, compared with 04, where the code came first?

- It was a change, and sometimes felt counterintuitive. I do see how it stops one from overengineering a program and implementing features that will never be used.

### What I did
For this exercise I got to try out TDD (Test Driven Development). Compared to how I've previously written tests, this was a change. It sometimes felt wrong to make tests pass with code that felt like "cheating". Tests came first, explaining what was to be expected behaviour. After the test fails, you implement the least amount of code to have the test pass. In the beginning the implementations to make the tests pass feel very wrong, but as the tests pile up and I refactored, it got a lot better.

I also tried out xfail to have the test fail be expected behaviour, like here: [5dfe255](https://github.com/IsakPreeps/susprog_assignment/commit/5dfe25507fae4e1e800807faefdd57767bbb80e8). However, during the majority of the workflow I left out the Xfail. The reason for this is because I felt the xfail left out a lot of good information to see what asserts I was getting, and pinpoint why some of the tests did not pass when I was expecting them too. Only after finishing did I realize that xfail might've been more important to the exercise than I first realized. The commits have good messages with Red and Green like this one [89ec2ec](https://github.com/IsakPreeps/susprog_assignment/commit/89ec2ec5c94660bc578745d639624c7fbe61f473), but Xfail is left out in them.
### An open question
At what scale is TDD a reasonable strategy to use? Simple games like the PigGame only have a few tests. But what about larger software with thousands of tests?
### What I think now
Initially the strategy TDD felt weird as code you write after the first few steps seem to make zero sense, and some times it felt useless because you kept rewriting your code over and over again as you got more tests to write and features to implement. 

With the finished exercise I do see the reason as to why TDD might be used. As long as the tests cover everything that is needed, the code does not do more than it needs to and it has no unnecessary features. It only does exactly what it should.

## 5 Code that is hard to test

<!--
Code that was not written to be tested: what made it hard (input, output, randomness, time, globals),
characterisation tests, seams, test doubles and monkeypatch.
-->

- Which of the things that made the code hard to test was the hardest to get around, and which seam solved it?

What things made the code hardest to test was when the functions required user input and results were printed to the screen. The seams that solved it were the say/ask instead of input/print. It's something I would've not thought out myself, but I can see now how useful seams are.
- Which characterisation tests would you keep now that the unit tests exist, and which would you delete? Why?

I would keep my characterisation tests, as they test the behaviour of the program, and that the functions work together the same if I were to change/refactor anything.
- When is monkeypatch the right tool, and when is it a sign that the code should change?

From what I've read and learned in the assignment, monkeypatch is good when you are not changing the code yet, and a good tool to get started. However when you start needing a lot of patches for it to work, it's a sign to start using seams.

### What I did
In this exercise I got to write tests for a program that is not designed well for testing. I tried out monkeypatch and seams. I found learning seams and how to make code easy to test interesting. The finished product as seen in [bb47e90](https://github.com/IsakPreeps/susprog_assignment/commit/bb47e90fb6a08723d5b8a9286dfe7a0da8df1615) is code that is easy to test, when it in the beginning requried user input and prints to the screen to verify that the program worked as intended. Tests should work by themselves, not needing any user input. Therefore introducing seams to replace e.g input with a predefined list takes user input out of the equation.
### An open question
When is monkeypatching enough to test code, and when should you start considering introducing seams?
### What I think now
I found this exercise interesting as seams are not something I've worked with previously, and I see how useful it is for testing. I believe that this exercise is, among the ones I've completed yet, the one I've learned most on regarding testing. It's more obvious for me now how to write my code so that it is easy to test.
## 6 Clean code

<!-- Names, functions, structure, smells and refactorings: the code you made cleaner, and the rules you broke. -->
- Which refactoring made the biggest difference to how easy the code is to read? Which made the smallest?

The biggest change was for me moving the logic for calculating the subtotal for each pizza with the extras. Having them in a seperate function made `reciept()` a lot shorter and easier to understand. The smallest change would probably be the function to calculate VAT. It's just a short calculation

- Did a step ever go red? What had you missed, and did you undo or debug?

Steps did go red a few times, but not because of anything major. It was mostly because of mismatched names or forgetting a parameter. I never had to undo a change.

- Where did the tests not protect you, and how did you notice?

Even though I was told to be able to write tests I never found a moment while refactoring where the tests did not protect me. On the contrary they helped me when I forgot something. Looking at the test told me what went wrong and I could fix it. 

### What I did
I started out with a program that writes a reciept for a pizza order. It works and has tests, but was in need of refactoring as the code had a lot of code smells. I also learned the names of these code smells, and those I found were: mysterious names, magic numbers, primitive obsessions, duplicated code, repeated conditionals and reciept did too much. There were also unclear comments present. 

Step by step I refactored the program to get rid of these code smells, and made use of the tests to make sure nothing went wrong during the process. One of the major issues was readability, the `reciept()` method was very cluttered. The refactor I did that I feel made most difference was [919a035](https://github.com/IsakPreeps/susprog_assignment/commit/919a03539bc70c67e7bda9fcf7086085a570ebd6). Here I moved the logic of calculating the cost of the pizzas out of `reciept()`. It made the function shorter and a lot easier to read. 
### An open question
Some changes I did do get rid of code smells also got me thinking:

Can code be clean even if it contains code smells?
### What I think now
After this exercise I've had the opportunity to learn about code smells and try myself to remedy them by refactoring. I believe I know more of what mistakes I should avoid making but also where refactoring should stop, when more changes would only make the program harder to understand.
## 7 Metrics

<!-- The numbers from ruff, radon, complexipy and coverage: what they showed, and what they did not. -->
- Which number surprised you most, and what explained it?
 
 The maintainability index mostly, as the exercise said it usually goes down after a refactor. However, I came to realise the reason why mine went up was because of my notes at the top, which were commented out.
- Which change in 07 made the code better without moving any number?

Getting rid of mysterious names made the code a lot better, but as also seen in this exercise does not change any of the measures.
- Would you trust a colleague who said "I refactored the code, and the maintainability index went up by 10"? What would you ask?

Not instantly, I would ask how they managed to improve the index that much. The colleague could have added a bunch of comments which doesn't really make any bigger difference. 
### What I did
In this exercise I got to compare the measurements of the previous exercise before and after my refactor. I got to see what measurements improved and which might have become worse. This exercise also showed me that the numbers do not tell the whole story, as chasing good measurements can result in misleading numbers if the code is not refactored with the right goals in mind.
### An open question
How can you know whether a refactoring has actually improved code quality when the metrics don't necessarily reflect the changes?
### What I think now
I can see all the good information you can recieve from these measurements, and where to start looking when refactoring based on the measured numbers. If you have a function with a very high complexity score, you might want to start there. 

I've also learned to have in mind the right goals when doing a refactor. Refactoring a code should be because you want clean, understandable code. Your goal should not be to get the best measurements possible, because that does not instantly mean ou have clean and maintainable code.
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

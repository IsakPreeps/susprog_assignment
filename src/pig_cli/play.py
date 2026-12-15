"""Pig in the terminal, you against the computer.

Written the quick way: it works, it has no tests, and it is hard to test.

What makes it hard to test:
#The functions have no parameters. Therefore seams are not possible
#The functions have input and print. It waits for a keyboard and prints go to the caller
#The dice cannot be manipulated, the dice is new for each function call
#There are no returns, therefore no way to verify the output
#Sleeps will make tests slow
"""

import random
import time

GOAL = 100
COMPUTER_HOLDS_AT = 20


def roll_die():
    return random.randint(1, 6)


def human_turn(score: int, roll=roll_die, ask=input, say=print) -> int:
    """Play a human turn and return the score"""
    turn_total = 0
    while True:
        answer = ask(f"Your turn total is {turn_total}. Roll or hold? [r/h] ")
        if is_hold(answer):
            score += turn_total
            say(f"You hold. Your score is {score}.")
            return score
        value = roll()
        if value == 1:
            say("You rolled a 1 and lose your turn total.")
            return score
        turn_total += value
        say(f"You rolled a {value}.")


def computer_turn(score: int, roll=roll_die, pause=0.5, say=print) -> int:
    """Plays the computer. Holds at the set limit or if it wins"""
    turn_total = 0
    while computer_wants_to_roll(score, turn_total):
        time.sleep(pause)  # so that you can follow what the computer does
        value = roll()
        if value == 1:
            say("The computer rolled a 1 and loses its turn total.")
            return score
        turn_total += value
        say(f"The computer rolled a {value}.")
    score += turn_total
    say(f"The computer holds. Its score is {score}.")
    return score


def play(your_score=0, computer_score=0, ask=input, say=print, roll=roll_die, pause=0.5) -> str:
    """Plays the game."""
    say(f"Pig: the first to {GOAL} wins. A 1 loses your turn total.")
    while True:
        your_score = human_turn(your_score, roll, ask, say)
        if your_score >= GOAL:
            say("You win!")
            return "you"
        computer_score = computer_turn(computer_score, roll, pause, say)
        if computer_score >= GOAL:
            say("The computer wins.")
            return "computer"
        say(f"You have {your_score}, the computer {computer_score}.")


def is_hold(answer: str) -> bool:
    """True if the answer means hold: h, in either case. Any other answer rolls."""
    return answer.strip().lower() == "h"


def computer_wants_to_roll(score, turn_total) -> bool:
    """True if the computer is not at the hold limit, or if not yet at the goal"""
    return turn_total < COMPUTER_HOLDS_AT and score + turn_total < GOAL


def main():
    while True:
        play()
        if input("Play again? [y/n] ") != "y":
            print("Bye!")
            return

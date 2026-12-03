# The dice example

## What it does
The program rolls 5 dice and returns the sum of all the  values. 
* `Dice` - Has the ability to `roll()`. It returns a value 1-6. 
* `Hand` - Can `roll()` all dice currently in hand, and display the total with `total()`. 
* The `main()` method is called from [__main__.py](src/dice/__main__.py). It creates a hand, rolls the dice and displays the result.
- Code for Dice & Hand: [dice.py](src/dice/dice.py)
## The code
```python
def __init__(self, count: int = 5, rng: random.Random | None = None) -> None:
    rng = rng or random.Random()
    self.dice = [Die(rng=rng) for _ in range(count)]
```
This is the code in the `Dice` class that shows how the Die gets its random number generator. the `__init__` method creates the generator with the python random module. Then for each Die that is to be created, the same generator is passed in. It is made like this, so that each Die uses the same generator when rolling the dice.
## Measurements
|Method|Cyclomatic complexity|Cognitive complexity|
|:-----|--------------------:|-------------------:|
|Die.roll|1|0|
|Hand.roll|2|0|
|Hand.__init__|3|1|
|Hand.total|3|1|
|Die.__init__|3|2|

The command required to run the measurement is `uv run poe metrics`. The numbers tell us how complex the code is. In this example the methods except for `Die.roll` have multiple possible branches/execution paths (Cyclomatic complexity). It however does not require much mental effort to understand as shown in the cognitive complexity numbers.

## Test coverage
![Coverage report for the dice package: every line is run by a test](img/coverage.png)
## Diagrams
```mermaid
classDiagram
    class Die {
        +sides: int
        +int: value
        +roll() list
    }

    class Hand {
        +dice: list
        +roll() list
        +total() int
    }

    Hand "1" *-- "*" Die 
```

```mermaid
flowchart TD
A([Start]) --> B[Create Hand with 5 Dice]
B --> C[Roll all Dice]
C --> D[Get all rolled Dice values]
D --> E[Calculate total]
E --> F[Print all rolled die values and total]
F --> G([End])
```
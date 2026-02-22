import random


def roll_dice():

    dice_drawing = {
        1: (
            "ـــــــ",
            "|  1   |",
            "|  .   |",
            "ـــــــ ",
        ),
         2: (
            "ـــــــ",
            "|  2   |",
            "|  . . |",
            "ـــــــ",
        ),
         3: (
            "ـــــــ",
            "| .3  |",
            "| . . |",
            "ـــــــ ",
        ),
         4: (
            "ـــــــ",
            "| 4. .|",
            "|  . .|",
            "ـــــــ ",
        ),
         5: (
            "ـــــــ",
            "|5. . .|",
            "|  . . |",
            "ـــــــ ",
        ),
         6: (
            "ـــــــ",
            "|6. . .|",
            "| . . .|",
            "ـــــــ ",
        ),
    }
    roll = input("Roll the dice? (Yes/No)")

    while roll.lower() == "Yes".lower():
        dice1 = random.randint(1, 6)
        dice2 = random.randint(1, 6)

        print("dice rolled: {} and {}".format(dice1, dice2))

        print("\n".join(dice_drawing[dice1]))
        print("\n".join(dice_drawing[dice2]))
        roll = input("Roll again ? (Yes/No): ")

roll_dice()
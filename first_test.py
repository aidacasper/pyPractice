import sys
import os
import time
from datetime import datetime


print("Running first python test program...")


def mainMenu():
   
    loadAnimation()

    exitVariable = 0

    while exitVariable != 1:
        clearScreen()
        print("-Simple Journal Program-")
        print("--menu--")
        print("[1]View Current Writings\n[2]Delete Current Writings\n[3]Add To Current Writings\n[4]Fun Animation\n[5]Exit\n")
    
        selection = input('Enter Selection:')
    
        if selection == '1':
            print("Current Writings:\n")
            viewWritings()
        elif selection == '2':
            deleteWritings()
        elif selection == '3':
            addWritings()
        elif selection == '4':
            animatedWalk()
        elif selection == '5':
            exitVariable = 1
            pass

def loadAnimation():
    spinner = ['|', '/', '-', '\\']

    for i in range(10):
        sys.stdout.write(f"\r {spinner[i % len(spinner)]}")
        sys.stdout.flush()
        time.sleep(0.1)


def clearScreen():
    os.system('cls' if os.name == 'nt' else 'clear')


def viewWritings():
    clearScreen()
    with open('save1.txt', 'r') as file:
        content = file.read()
        print(content, "\n\n")

    input("press enter to return to main menu...")


def deleteWritings():
    clearScreen()
    with open('save1.txt', 'w') as file:
        pass

    print("Writings Successfully Deleted.")
    loadAnimation()


def addWritings():
    clearScreen()
    confirm = 0
    while confirm != 1:
        i = input('type something: ')
        ts_int = int(time.time())
        dt_object = datetime.fromtimestamp(ts_int)
        dt_string = dt_object.strftime("%Y-%m-%d %H:%M:%S")
        print("You wrote:'", i, "', would you like to save this? [y/n]:")
        option = input()
        if option == 'y':
            i += " ["
            i += dt_string
            i += "]"
            with open('save1.txt', 'a', encoding='utf-8') as file:
                file.write("\n")
                file.write(i)

        print("Would you like to type something else? ")
        option = input('[y/n]:')
        if option == 'n':
            confirm += 1

FRAMES = [
    # Frame 0: Standing/Starting step
    [
        "  O  ",
        " /|\\ ",
        " / \\ ",
        "     "
    ],
    # Frame 1: Stride open
    [
        "  O  ",
        " /|\\ ",
        " /  \\",
        "     "
    ],
    # Frame 2: Passing state (legs together)
    [
        "  O  ",
        "  |  ",
        "  |  ",
        "     "
    ],
    # Frame 3: Alternate stride open
    [
        "  O  ",
        " /|\\ ",
        " \\  /",
        "     "
    ]
]

def animatedWalk():
    sys.stdout.write("\033[?25l")
    sys.stdout.flush()

    os.system('cls' if os.name == 'nt' else 'clear')

    try:
        for position in range(30):
            current_frame = FRAMES[position % len(FRAMES)]

            output = "\033[H"

            padding = " " * position
            for row in current_frame:
                output += f"{padding}{row}\n"

            sys.stdout.write(output)
            sys.stdout.flush()

            time.sleep(0.09)

    except KeyboardInterrupt:
        pass
    finally:
        sys.stdout.write("\033[?25h\n")
        sys.stdout.write("BYE 4 NOW!")
        sys.stdout.flush()


mainMenu()


print("Terminating first python test program...")
loadAnimation()
animatedWalk()

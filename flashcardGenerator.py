import os
import shutil

terminal_size = shutil.get_terminal_size()

cols = terminal_size.columns

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

while True:

    print("________".center(cols))
    print("")

    front = input("Front\n")
    print("")
    back = input("Back\n")

    message = '"'+back+'","1","'+front+'"\n'

    with open("import.txt", "a") as file:
        file.write(message)

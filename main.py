import os

def main () :
    game_active:bool = True
    while game_active:
        os.system('clear')
        print('Welcome to Castle Storm.')
        choice = input('\nPlease select an option,\n1. New Game\n2. Continue(WIP)\n3. Quit\n>>')
        match choice:
            case "1":
                print("First option was selected")    
            case "2":
                print("Second option was selected, this is a Work In Progress!!")
            case "3":
                print("Quitting the application")
                game_active = False
            case _:
                print("Option does not exist, please select an existing option")

if __name__ == "__main__":
    main()
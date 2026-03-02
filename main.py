import Pet

# List of allowed pet types
PET_TYPES = ["dog", "dragon", "cat"]


def make_pet():
    """
    Creates a new pet by asking the user for type and name.
    Validates that the chosen type exists in PET_TYPES.

    :param: None
    :return: Pet.Pet - A new Pet object created with user input.
    """
    print("lets create your pet!!!")
    pet_type = input("which type of pet you would like to create: dog, dragon or cat? ")
    while pet_type not in PET_TYPES:
        print(f"{pet_type} is not a valid pet type. try again...")
        pet_type = input("which type of pet you would like to create: dog, dragon or cat? ")
    name = input("choose a name to your pet: ")
    return Pet.Pet(pet_type, name)


def game_menu():
    """
    Displays the list of available actions to the user.

    :param: None
    :return: None
    """
    print("""list of available actions: \n
          1.sleep \n
          2.play \n
          3.eat""")


def start_game():
    """
    Starts the main game loop.
    Creates a pet and repeatedly asks the user to choose actions.

    :param: None
    :return: None
    """
    # Create the pet
    pet = make_pet()

    # Main game loop 
    while True:
        game_menu()
        choice = input("enter which action do you want to do (the number of the action): ")

        # Perform action based on choice
        if choice == "1":
            pet.sleep()

        elif choice == "2":
            pet.play()

        elif choice == "3":
            pet.eat()

        elif choice == "4":
            pet.free_points()

        else:
            print("not a valid option. try again...")


def main():
    """
    Entry point of the program.

    :param: None
    :return: None
    """
    start_game()


if __name__ == "__main__":
    main()
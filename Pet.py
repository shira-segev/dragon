import math, random

# Maximum and minimum allowed values for pet stats
MAX_VALUE = 100
MIN_VALUE = 0

# Sleep effect constants
SLEEP_ENERGY_POINTS = 10
SLEEP_HUNGER_POINTS = 5

# Food menu: (food_name, points_value, category)
FOOD_MENU = [("banana", 10, "vegan"), ("apple", 10, "vegan"), ("carrot", 10, "vegan"), ("banana", 10, "vegan"),
                ("banana", 10, "pastry"), ("banana", 10, "pastry"), ("banana", 10, "pastry"), ("banana", 10, "pastry"),
                ("cheese", 30, "protein"),("omelet", 30, "protein"),("chicken", 30, "protein"), ("meat", 30, "protein"),]

# Games menu: (game_name, happiness_points)
GAMES_MENU = [("Jumping Rope", 25), ("Football", 40), ("Tennis", 40), ("Trampoline", 25)]

# Energy reduction after playing
PLAY_ENERGY_POINTS = 10

# Happiness change in free points game
FREE_POINTS_HAPPINESS_POINTS = 20

# Points rewarded per action
SLEEP_POINTS = 5
EAT_POINTS = 10
PLAY_POINTS = 20


class Pet:
    """
    Represents a virtual pet with hunger, happiness, energy and points.
    Provides actions such as eat, sleep, play and free_points.
    """

    def __init__(self, pet_name: str, pet_type: str):
        """
        Initializes a new Pet object.

        :param pet_name: str - Name of the pet.
        :param pet_type: str - Type/species of the pet.
        :return: None
        """
        self.name = pet_name
        self.type = pet_type
        self.hunger = MIN_VALUE 
        self.happiness = MAX_VALUE
        self.energy = MAX_VALUE
        self.points = MIN_VALUE
        self.history = []
        self.general_rate = self.general_rate_culc()

    def general_rate_culc(self):
        """
        Calculates the general average rate of the pet
        based on happiness, hunger and energy.

        :param: None
        :return: float - Average value of happiness, hunger and energy.
        """
        return float((self.happiness + (MAX_VALUE - self.hunger) + self.energy) / 3)

    def display(self, text_msg: str):
        """
        Displays a message and the current status of the pet.

        :param text_msg: str - Message describing the action performed.
        :return: None
        """
        print(text_msg)
        print(f"""current pet's status: hunger- {self.hunger}. happiness- {self.happiness}. energy- {self.energy}.
               POINTS = {self.points}. GENERAL_RATE = {self.general_rate}""")

    def add_to_history(self, text_msg: str):
        """
        Adds an action message to the pet's history list.

        :param text_msg: str - Action description to store.
        :return: None
        """
        self.history.append(text_msg)

    def end_of_action(self, text_msg: str):
        """
        Performs end-of-action updates:
        recalculates general rate, displays status, and saves history.

        :param text_msg: str - Description of the action performed.
        :return: None
        """
        self.general_rate = self.general_rate_culc()
        self.display(text_msg)
        self.add_to_history(text_msg)

    def in_range(self, change_amount: int, current: int, action: str):
        """
        Ensures a stat remains between 0 and 100 after change.

        :param change_amount: int - Amount to increase or decrease.
        :param current: int - Current stat value.
        :param action: str - "plus" to increase, otherwise decrease.
        :return: int - Updated stat value within allowed range (0–100).
        """
        if action == "plus":
            if current + change_amount > 100:
                return 100
            else:
                return current + change_amount
        else:
            if current - change_amount < 0:
                return 0
            else:
                return current - change_amount

    def show_food_menu(self):
        """
        Displays the food menu and allows user to choose food.

        :param: None
        :return: tuple - Selected food item (name, points, category).
        """
        valid = False
        while not valid:
            food_num = 1
            for item in FOOD_MENU:
                print(f"{food_num}. {item[0]}: -{item[1]} Hunger points +{item[1]} energy points")
                food_num += 1
            choice = int(input("what would you like to eat? enter the food number"))
            if choice > 0 and choice <= len(FOOD_MENU):
                valid = True
                return FOOD_MENU[choice -1]
            else:
                print("no such a game. try again...")

    def eat(self):
        """
        Feeds the pet using selected food.
        Updates hunger, energy and points.

        :param: None
        :return: None
        """
        food = self.show_food_menu()
        self.hunger = self.in_range(food[1], self.hunger, "minus")
        self.energy = self.in_range(food[1], self.energy, "plus")
        self.points += EAT_POINTS
        text_msg = f"{self.name} ate {food[0]}"
        self.end_of_action(text_msg)

    def sleep(self):
        """
        Lets the pet sleep for a number of hours.
        Increases energy and hunger based on sleep hours.

        :param: None
        :return: None
        """
        print(f"""for every hour of sleep you will receive 10 sleep points and 5 hunger points will waist
        (your max sleep point is 100 not metter the sleep hours you will have.)""")
        hours = int(input("how match sleep hours would you liked to have?"))
        self.energy = self.in_range(SLEEP_ENERGY_POINTS * hours, self.energy, "plus")
        self.hunger = self.in_range(SLEEP_HUNGER_POINTS * hours, self.hunger, "plus")
        self.points += SLEEP_POINTS
        text_msg = f"{self.name} sleep {hours} hours"
        self.end_of_action(text_msg)

    def show_games_menu(self):
        """
        Displays the games menu and allows user to choose a game.

        :param: None
        :return: tuple - Selected game item (name, happiness_points).
        """
        valid = False
        while not valid:
            game_num = 1
            for item in GAMES_MENU:
                print(f"{game_num}. {item[0]}: +{item[1]} happines points -{PLAY_ENERGY_POINTS} energy points")
                game_num += 1
            choice = int(input("what would you like to play? enter the game number: "))
            if choice > 0 and choice <= len(GAMES_MENU):
                valid = True
                return GAMES_MENU[choice -1]
            else:
                print("no such a game. try again...")

    def play(self):
        """
        Plays a selected game with the pet.
        Increases happiness, decreases energy, and adds points.

        :param: None
        :return: None
        """
        game = self.show_games_menu()
        self.happiness = self.in_range(game[1], self.happiness, "plus")
        self.energy = self.in_range(PLAY_ENERGY_POINTS, self.energy, "minus")
        self.points += PLAY_POINTS
        text_msg = f"{self.name} play {game}"
        self.end_of_action(text_msg)

    def free_points(self):
        """
        A guessing game where the user has 3 attempts
        to guess a random number of points.
        Affects happiness, energy and total points.

        :param: None
        :return: None
        """
        points = random.randint(1,11)
        print("if you will guess the random amount of points in 3 guesses, you will receive them!!!")
        guess_num = 1
        guess_points = 0
        correct = False
        while not correct and guess_num <= 3:
            guess_points = int(input(f"guess num {guess_num}:"))
            if guess_points == points:
                correct = True
                print("good job!!!")
                self.points += points
                self.happiness = self.in_range(FREE_POINTS_HAPPINESS_POINTS, self.happiness, "plus")
            else:
                print("not the correct answer :(")
                self.happiness = self.in_range(FREE_POINTS_HAPPINESS_POINTS, self.happiness, "minus")

            guess_num += 1
        
        self.energy = self.in_range(PLAY_ENERGY_POINTS, self.energy, "minus")
        text_msg = f"{self.name} play the free points game"
        self.end_of_action(text_msg)
class Player():  #items будет в инвентаре из items.py

    def __init__(self, name, health, location):
        self.name = name
        self.health = health
        self.location = location
        self.inventory = []
        self.character_class = None
        self.level = 0

    def choose_location():
        user_input_location = input("Where do you want to go? (forest/mountain/cave/castle): ")

    def set_characther_class(self, character_class):
        self.character_class = character_class

    def characther_health(self, health):
        pass

    def move_location(self, new_location):
        self.location = new_location

    def characther_level(self, level):
        pass

    def get_damage(self,damage):
        pass

    def show_inventory(self):
        return self.inventory

    def add_to_inventory(self, item):
        self.inventory.append(item)

    def remove_from_inventory(self, item):
        pass


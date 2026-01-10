from random import choice

class Events():
    def __init__(self):
        self.events = {}

    def add_event(self, event_name, event_description):
        self.events[event_name] = event_description

    def get_event(self, event_name):
        return self.events.get(event_name, "Event not found.")

    def random_event(self):
        file_path = 'events.txt'
        with open(file_path, 'r') as file:
            events = file.read().split('\n\n')
        
        return choice(events)
    
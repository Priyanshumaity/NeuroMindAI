import json
import os


class Memory:
    def __init__(self):

        self.file = "brain.json"

        self.load()

    def load(self):

        if not os.path.exists(self.file):
            self.data = {}
            self.save()
            return

        try:
            with open(self.file, "r") as f:
                self.data = json.load(f)

        except json.JSONDecodeError:
            self.data = {}
            self.save()

    def save(self):

        with open(self.file, "w") as f:
            json.dump(self.data, f, indent=4)

    def add_memory(self, person, information):

        if person not in self.data:
            self.data[person] = []

        self.data[person].append(information)

        self.save()

    def get_memory(self, person):

        return self.data.get(person, [])

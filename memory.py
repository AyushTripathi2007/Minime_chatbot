import json
import os
class Memory:
    def __init__(self, filename="memory.json"):
        self.filename = filename
        self.facts = self.load()
    def load(self):
        if not os.path.exists(self.filename):
            return []
        with open(self.filename, "r", encoding="utf-8") as f:
            return json.load(f)
    def save(self):
        with open(self.filename, "w", encoding="utf-8") as f:
            json.dump(self.facts, f, indent=2)
    def add(self, fact):
        self.facts.append(fact)
        self.save()
    def forget(self, number):
        if 1 <= number <= len(self.facts):
            self.facts.pop(number - 1)
            self.save()
            return True
        return False
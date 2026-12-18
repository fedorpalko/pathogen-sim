import random

class Host:
    def __init__(self, species, health, state, immune_strength):
        self.species = species
        self.health = health    
        self.state = state
        self.immune_strength = immune_strength

    def recover(self):
        options = ["recovered", "not recovered"]
        res = random.choices(options, weights=[self.immune_strength, 1 - self.immune_strength])[0]
        if res == "recovered":
            self.state = "R"
            self.health += 10
        if res == "not recovered":
            self.health -= 10

    def die(self):
        if self.health <= 0:
            self.state = "D"
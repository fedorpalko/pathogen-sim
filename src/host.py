import random

class Host:
    def __init__(self, species, state, age, exposed_days):
        self.species = species
        self.state = state
        self.age = age
        self.exposed_days = exposed_days

    def recover(self):
        options = ["recovered", "not recovered"]
        res = random.choices(options, weights=[100 / self.age, 1 - 100 / self.age])[0]
        if res == "recovered":
            self.state = "R"
        return res
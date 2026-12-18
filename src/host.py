import random

class Host:
    def __init__(self, species, state, age, exposed_days):
        self.species = species
        self.state = state
        self.age = age
        self.exposed_days = exposed_days

    def recover(self):
        options = ["recovered", "not recovered"]
        res = random.choices(options, weights=[self.age / 100, 1 - self.age / 100])[0]
        if res == "recovered":
            self.state = "R"
        return res
import random

class Pathogen:
    def __init__(self, name, infection_rate, mortality_rate, strength):
        self.name = name
        self.infection_rate = infection_rate
        self.mortality_rate = mortality_rate
        self.strength_coefficient = strength

    def infect(self, host, strength):
        base = 20
        events = ["infected", "not infected"]
        res = random.choices(events, weights=[self.infection_rate, 1 - self.infection_rate])[0]
        if res == "infected":
            host.health -= strength
        return res


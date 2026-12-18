import random

class Pathogen:
    def __init__(self, name, infection_rate, mortality_rate, strength, infectious_period):
        self.name = name
        self.infection_rate = infection_rate
        self.mortality_rate = mortality_rate
        self.strength = strength
        self.infectious_period = infectious_period

    def infect(self, host):
        events = ["infected", "not infected"]
        res = random.choices(events, weights=[self.infection_rate, 1 - self.infection_rate])[0]
        if res == "infected":
            host.health -= self.strength
        return res


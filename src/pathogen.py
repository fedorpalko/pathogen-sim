import random

class Pathogen:
    def __init__(self, name, infection_rate, mortality_rate):
        self.name = name
        self.infection_rate = infection_rate
        self.mortality_rate = mortality_rate

    def infect(self, host):
        events = ["infected", "not infected"]
        return random.choices(events, weights=[self.infection_rate, 1 - self.infection_rate])[0]
    

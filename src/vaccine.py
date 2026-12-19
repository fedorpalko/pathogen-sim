import math
import random
from host import Host

class Vaccine:
    def __init__(self, name, target_pathogen, dev_time, doses_per_day):
        self.name = name
        self.target_pathogen = target_pathogen
        resistance = target_pathogen.resistance
        # Resistance (0-1) stretches development time: up to 2x at resistance 1
        self.dev_time = math.ceil(dev_time * (1 + resistance))
        self.days_developed = 0
        self.doses_per_day = doses_per_day
        self.stockpile = 0
        # Efficacy rises with the planned development time (diminishing returns toward 100%),
        # then is scaled down by resistance: 0 -> full efficacy, 1 -> no protection
        self.efficacy = (1 - math.exp(-dev_time / 50)) * (1 - resistance)

    @property
    def is_ready(self):
        return self.days_developed >= self.dev_time

    def start_development(self):
        print(f"Developing vaccine {self.name} for {self.target_pathogen.name} ({self.dev_time} days)...")

    def develop_one_day(self):
        """Advance one day: develop until ready, then add a day's production to the stockpile."""
        if self.is_ready:
            self.stockpile += self.doses_per_day
            return
        self.days_developed += 1
        if self.is_ready:
            print(f"\nVaccine {self.name} for {self.target_pathogen.name} developed with efficacy {self.efficacy * 100:.2f}%, supply {self.doses_per_day} doses/day.")

    def vaccinate(self, host):
        """Give a dose to a susceptible host if one is in stock. Returns True if a dose was used."""
        if not (self.is_ready and host.state == "S" and self.stockpile > 0):
            return False
        self.stockpile -= 1
        if random.random() < self.efficacy:
            host.state = "R"
        return True

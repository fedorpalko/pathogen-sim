import math
import random
from host import Host

class Vaccine:
    def __init__(self, name, target_pathogen):
        self.name = name
        self.target_pathogen = target_pathogen
        p = target_pathogen
        # Research starts only once the outbreak is noticed: detection lag grows with how long
        # the pathogen stays silent (incubation) and how slowly it spreads (lower infection rate)
        self.start_delay = round(2 * p.incubation_period + 10 * (1 - p.infection_rate))
        # Stronger and more resistant pathogens take longer to develop a vaccine for (up to 2x)
        self.dev_time = math.ceil((60 + 40 * p.strength) * (1 + p.resistance))
        # Efficacy rises with development time (diminishing returns), then resistance scales it down
        self.efficacy = (1 - math.exp(-self.dev_time / 50)) * (1 - p.resistance)
        self.days_elapsed = 0
        self.days_developed = 0
        self.doses_per_day = 0  # set once the population is known
        self.stockpile = 0

    @property
    def is_ready(self):
        return self.days_developed >= self.dev_time

    def start_development(self, population):
        # Production capacity scales with the population: 0.5% of it per day once approved
        self.doses_per_day = max(1, round(population * 0.005))
        print(f"Vaccine {self.name} for {self.target_pathogen.name}: research starts day {self.start_delay}, "
              f"takes {self.dev_time} days, then {self.doses_per_day} doses/day.")

    def develop_one_day(self):
        """Advance one day: wait for research to start, develop until ready, then stockpile doses."""
        self.days_elapsed += 1
        if self.days_elapsed <= self.start_delay:
            return
        if self.is_ready:
            self.stockpile += self.doses_per_day
            return
        self.days_developed += 1
        if self.is_ready:
            print(f"\nVaccine {self.name} for {self.target_pathogen.name} developed on day {self.days_elapsed} "
                  f"with efficacy {self.efficacy * 100:.2f}%, supply {self.doses_per_day} doses/day.")

    def vaccinate(self, host):
        """Give a dose to a susceptible host if one is in stock. Returns True if a dose was used."""
        if not (self.is_ready and host.state == "S" and self.stockpile > 0):
            return False
        self.stockpile -= 1
        if random.random() < self.efficacy:
            host.state = "R"
        return True

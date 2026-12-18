import math
import random
from host import Host

class Vaccine:
    def __init__(self, name, target_pathogen, dev_time):
        self.name = name
        self.target_pathogen = target_pathogen
        self.dev_time = dev_time
        self.days_developed = 0
        # Efficiency rises with development time, with diminishing returns toward 100%
        self.efficiency = 1 - math.exp(-dev_time / 50)

    @property
    def is_ready(self):
        return self.days_developed >= self.dev_time

    def start_development(self):
        print(f"Developing vaccine {self.name} for {self.target_pathogen.name} ({self.dev_time} days)...")

    def develop_one_day(self):
        """Advance development by one day; no-op once the vaccine is ready."""
        if self.is_ready:
            return
        self.days_developed += 1
        if self.is_ready:
            print(f"\nVaccine {self.name} for {self.target_pathogen.name} developed with efficiency {self.efficiency * 100:.2f}%.")

    def vaccinate(self, host):
        if self.is_ready and host.state == "S":
            result = random.choices(["vaccinated", "not vaccinated"], weights=[self.efficiency, 1 - self.efficiency])[0]
            if result == "vaccinated":
                host.state = "R"

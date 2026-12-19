import random
import time
import sys
from vaccine import Vaccine

# this was written by Claude
def progress_bar(done, total, width=40):
    filled = int(width * done / total)
    bar = "#" * filled + "-" * (width - filled)
    sys.stdout.write(f"\rDay {done}/{total} [{bar}] {done / total * 100:5.1f}%")
    sys.stdout.flush()

class Pathogen:
    def __init__(self, name, infection_rate, mortality_rate, strength, infectious_period, incubation_period, resistance):
        self.name = name
        self.infection_rate = infection_rate
        self.mortality_rate = mortality_rate
        self.strength = strength
        self.infectious_period = infectious_period
        self.incubation_period = incubation_period
        if not 0 <= resistance <= 1:
            raise ValueError("resistance must be between 0 and 1")
        self.resistance = resistance  # 0 = easy to vaccinate against, 1 = fully resistant
        
    def infect(self, host):
        events = ["infected", "not infected"]
        res = random.choices(events, weights=[self.infection_rate, 1 - self.infection_rate])[0]
        return res
    
    def release(self, hosts, days, vaccine):
        patient_alpha = random.randint(0, len(hosts) - 1)
        hosts[patient_alpha].state = "E"
        print(f"Starting simulation for {self.name} for {days} days at a sample of {len(hosts)} possible hosts...\nSeeded patient zero at index {patient_alpha}...")
        vaccine.start_development(len(hosts))
        for d in range(days):
            vaccine.develop_one_day()  # development runs alongside the outbreak
            x = 1 - (1-self.mortality_rate) ** (1 / (self.infectious_period))
            dead_hosts = [h for h in hosts if h.state == "D"]
            for host in hosts:
                daily = x * (host.age / 8)
                if host.state == "S":
                    vaccine.vaccinate(host)  # no-op until the vaccine is ready
                    if host.state == "S" and self.infect(host) == "infected":
                        host.state = "E"
                        host.exposed_days += 1
                if host.state == "E":
                    if host.exposed_days > self.incubation_period:
                        host.state = "I"    
                        host.exposed_days = 0
                    else:
                        host.exposed_days += 1
                if host.state == "I":
                    if random.random() < daily:
                        host.state = "D"
                    else:
                        host.recover()
            progress_bar(d + 1, days)
        print()
        print(f"Simulation for {self.name} ended after {days} days.\nDeath rate: {len(dead_hosts) / len(hosts) * 100:.2f}%\nRemaining patients alive: {len(hosts) - len(dead_hosts)}.")
import random
import time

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
    
    def release(self, hosts, days):
        patient_alpha = random.randint(0, len(hosts) - 1)
        hosts[patient_alpha].state = "I"
        
        for d in range(days):
            daily = 1 - (1-self.mortality_rate) ** (1 / (self.infectious_period))
            infected_hosts = [h for h in hosts if h.state == "I"]
            susceptible_hosts = [h for h in hosts if h.state == "S"]
            recovered_hosts = [h for h in hosts if h.state == "R"]
            dead_hosts = [h for h in hosts if h.state == "D"]
            for host in hosts:
                if host.state == "S":
                    result = self.infect(host)
                    if result == "infected":
                        host.state = "I"
                if host.state == "I":    
                    if random.random() < daily or host.health <= 0:
                        host.state = "D"
                    else:
                        host.recover()
        print(f"Simulation for {self.name} ended after {days} days.\nDeath rate: {len(dead_hosts) / len(hosts) * 100:.2f}%\nRemaining patients alive: {len(hosts) - len(dead_hosts)}.")


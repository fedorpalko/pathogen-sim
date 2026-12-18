from pathogen import Pathogen
from host import Host
import random
import time

def main():
    p = Pathogen("Virus", 0.5, 0.1, 20)
    days = 10
    hosts = []
    for i in range(1000):
        h = Host("Human", random.randint(50, 150), "S", random.uniform(0.1, 0.9))
        hosts.append(h)

    patient_alpha = random.randint(0, len(hosts) - 1)
    hosts[patient_alpha].state = "I"

    for d in range(days):
        daily = 1 - (1-p.mortality_rate) ** (1 / (d+1))
        infected_hosts = [h for h in hosts if h.state == "I"]
        susceptible_hosts = [h for h in hosts if h.state == "S"]
        recovered_hosts = [h for h in hosts if h.state == "R"]
        dead_hosts = [h for h in hosts if h.state == "D"]
        print(f"Day {d + 1} / Infected: {len(infected_hosts)}, Susceptible: {len(susceptible_hosts)}, Recovered: {len(recovered_hosts)}, Dead: {len(dead_hosts)}")
        for host in hosts:
            if host.state == "S":
                result = p.infect(host)
                if result == "infected":
                    host.state = "I"
            if host.state == "I":
                host.recover()
            if host.state == "I":
                host.die()
            if random.random() < daily:
                host.state = "D"

        time.sleep(1)

    print(f"Simulation ended after {days} days.\nDeath rate: {len(dead_hosts) / len(hosts) * 100:.2f}%\nRemaining patients alive: {len(hosts) - len(dead_hosts)}.")

if __name__ == "__main__":
    main()
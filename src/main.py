from pathogen import Pathogen
from host import Host
from vaccine import Vaccine
import random

def main():
    # Pathogen(name, infection_rate, mortality_rate, strength, infectious_period, incubation_period)
    # Values are rough, simulation-friendly approximations, not epidemiological data.
    ebola = Pathogen("Ebola", 0.3, 0.5, 0.8, 14, 7, 0.2)

    p = ebola  # swap this to simulate a different pathogen
    v = Vaccine("Vaccine φ", p, 75, doses_per_day=2000)
    hosts = []
    for i in range(100000):
        h = Host("Human", "S", random.randint(0, 100), 0)
        hosts.append(h)

    p.release(hosts, 360, v)
if __name__ == "__main__":
    main()
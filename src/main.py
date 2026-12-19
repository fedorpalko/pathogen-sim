from pathogen import Pathogen
from host import Host
from vaccine import Vaccine
import random

def main():
    # Pathogen(name, infection_rate, mortality_rate, strength, infectious_period, incubation_period)
    # Values are rough, simulation-friendly approximations, not epidemiological data.
    ebola = Pathogen("Ebola", 0.3, 0.5, 0.8, 14, 7, 0.9)
    killervirus = Pathogen("KillerVirus", 1, 1, 1.0, 1, 1, 1)

    p = killervirus  # swap this to simulate a different pathogen
    v = Vaccine("Good Luck", p)
    hosts = []
    for i in range(100000):
        h = Host("Human", "S", random.randint(0, 100), 0)
        hosts.append(h)

    p.release(hosts, 360, v)
if __name__ == "__main__":
    main()
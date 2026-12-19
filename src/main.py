from pathogen import Pathogen
from host import Host
from vaccine import Vaccine
import random

def main():
    # Pathogen(name, infection_rate, mortality_rate, strength, infectious_period, incubation_period)
    # Values are rough, simulation-friendly approximations, not epidemiological data.
    ebola = Pathogen("Ebola", 0.3, 0.5, 0.8, 14, 7)
    hiv = Pathogen("HIV", 0.05, 0.8, 0.6, 3650, 365)
    black_plague = Pathogen("Black Plague", 0.5, 0.6, 0.9, 10, 4)
    covid19 = Pathogen("COVID-19", 0.6, 0.02, 0.5, 10, 5)
    spanish_flu = Pathogen("Spanish Flu", 0.5, 0.1, 0.7, 7, 2)
    smallpox = Pathogen("Smallpox", 0.4, 0.3, 0.8, 21, 12)
    measles = Pathogen("Measles", 0.9, 0.02, 0.6, 8, 11)
    cholera = Pathogen("Cholera", 0.3, 0.4, 0.6, 7, 2)
    rabies = Pathogen("Rabies", 0.01, 0.99, 0.9, 10, 60)
    marburg = Pathogen("Marburg", 0.25, 0.7, 0.85, 12, 7)
    tuberculosis = Pathogen("Tuberculosis", 0.1, 0.15, 0.5, 180, 60)
    common_cold = Pathogen("Common Cold", 0.5, 0.0001, 0.2, 7, 2)

    p = black_plague  # swap this to simulate a different pathogen
    v = Vaccine("Vaccine φ", p, 75, doses_per_day=2000)
    hosts = []
    for i in range(100000):
        h = Host("Human", "S", random.randint(0, 100), 0)
        hosts.append(h)

    p.release(hosts, 360, v)
if __name__ == "__main__":
    main()
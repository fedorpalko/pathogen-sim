from pathogen import Pathogen
from host import Host
from vaccine import Vaccine
import random

def main():
    p = Pathogen("COVID-19", 0.3, 0.02, 1, 14, 5)
    v = Vaccine("Sputnik", p, 75)
    hosts = []
    for i in range(100000):
        h = Host("Human", "S", random.randint(0, 100), 0)
        hosts.append(h)

    p.release(hosts, 360, v)
if __name__ == "__main__":
    main()
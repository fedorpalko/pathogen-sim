from pathogen import Pathogen
from host import Host
import random
import time

def main():
    killer = Pathogen("Killer Virus", 0.05, 0.5, 50, 7)
    spreader = Pathogen("Spreader Virus", 0.5, 0.01, 10, 14)
    hosts = []
    for i in range(1000):
        h = Host("Human", random.randint(50, 150), "S", random.uniform(0.1, 0.9))
        hosts.append(h)

    killer.release(hosts, 30)
if __name__ == "__main__":
    main()
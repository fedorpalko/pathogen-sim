from pathogen import Pathogen
from host import Host
import random

def main():
    p = Pathogen("Killer Virus", 0.05, 0.5, 50, 7, 5)
    hosts = []
    for i in range(1000):
        h = Host("Human", "S", random.randint(0, 100), 0)
        hosts.append(h)

    p.release(hosts, 30)
if __name__ == "__main__":
    main()
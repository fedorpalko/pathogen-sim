from pathogen import Pathogen
from host import Host
import random

def main():
    p = Pathogen("COVID-19", 0.3, 0.02, 1, 14, 5)
    hosts = []
    for i in range(100000):
        h = Host("Human", "S", random.randint(0, 100), 0)
        hosts.append(h)

    p.release(hosts, 720)
if __name__ == "__main__":
    main()
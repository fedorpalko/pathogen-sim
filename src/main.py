from pathogen import Pathogen
from host import Host

def main():
    p = Pathogen("Virus", 0.5, 0.1, 20)
    h = Host("Human", 100)
    result = p.infect(h, p.strength_coefficient)
    print(f"The host {h.species} was {result} by the pathogen {p.name}. The host's health is now {h.health}.")

if __name__ == "__main__":
    main()
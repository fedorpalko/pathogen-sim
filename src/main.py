from pathogen import Pathogen

def main():
    p = Pathogen("Virus", 0.5, 0.1)
    host = "Human"
    result = p.infect(host)
    print(f"The host {host} was {result} by the pathogen {p.name}.")

if __name__ == "__main__":
    main()
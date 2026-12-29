from dataclasses import dataclass


@dataclass
class Airport:
    id: int
    iata_code: str
    airport: str
    city: str
    state: str

    def __str__(self):
        return f"{self.iata_code} - {self.airport} ({self.state})"

    # TODO: Aggiungere i metodi necessari per usare Airport come nodo di un grafo NetworkX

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

    def __repr__(self):
        return self.__str__()

    def __hash__(self):
        return hash(self.iata_code)

    def __eq__(self, other:object):
        if not isinstance(other, Airport):
            return NotImplemented
        return self.iata_code == other.iata_code
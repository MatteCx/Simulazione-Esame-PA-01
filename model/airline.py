from dataclasses import dataclass


@dataclass
class Airline:
    id: int
    iata_code: str
    airline: str

    def __str__(self):
        return f"{self.airline} ({self.iata_code})"

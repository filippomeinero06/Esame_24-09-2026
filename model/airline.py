from dataclasses import dataclass

@dataclass
class Airline:
    ID : int
    IATA_CODE : str
    AIRLINE : str

    def __str__(self):
        return f"{self.IATA_CODE} - {self.AIRLINE}"

    def __hash__(self):
        return hash(self.ID)

from dataclasses import dataclass


@dataclass
class Stazione:
    id: int
    nome: str
    localita: str
    altitudine: int
    binari: int
    attiva: bool

    def __eq__(self, other):
        # Due oggetti Stazione sono uguali se hanno lo stesso id
        return isinstance(other, Stazione) and self.id == other.id

    def __hash__(self):
        # Necessario affinché NetworkX possa usare gli oggetti Stazione come nodi del grafo
        return hash(self.id)

    def __str__(self):
        # Formato richiesto dalla schermata di output: [1] Albaverde (Piana Azzurra)
        return f"[{self.id}] {self.nome} ({self.localita})"

    def __repr__(self):
        return f"[{self.id}] {self.nome} ({self.localita})"
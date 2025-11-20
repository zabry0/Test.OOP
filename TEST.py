# - Šablona pro tvorbu zvířat v zoologické zahradě
class Zvire:
    # Konstruktor (__init__):
    # - Vytváří nové zvíře v zoo
    def __init__(self, jmeno, vek, druh, umisteni, id):
        self.jmeno = jmeno
        self.vek = vek
        self.druh = druh
        self.umisteni = umisteni
        self.id = id
    # Metoda:
    # - Základní zvuk, pokud není specifikován
    def dela_zvuk(self):
        return "Neznámý zvuk"
    def info(self):
        return f"{self.jmeno} má {self.vek} let a je to {self.druh} umístěné v {self.umisteni} (ID: {self.id})."
# Dědičnost (Inheritance):
# - Třída Lev dědí všechny vlastnosti z třídy Zvire
class Lev(Zvire):
    def __init__(self, jmeno, vek, oblast):
        super().__init__(jmeno, vek, "Lev", "Savany", 1)
        self.oblast = oblast  # např. Afrika, Asie
    def dela_zvuk(self):
        return "Řev"
class Slon(Zvire):
    def __init__(self, jmeno, vek, hmotnost):
        super().__init__(jmeno, vek, "Slon", "Džungle", 2)
        self.hmotnost = hmotnost  # v kilogramech
    def dela_zvuk(self):
        return "Tuuuuuuu!"
class Opice(Zvire):
    def __init__(self, jmeno, vek, druh):
        super().__init__(jmeno, vek, druh, "Les", 3)
        self.druh = druh  # např. šimpanz, gorila
    def dela_zvuk(self):
        return "Huhahahaa!"
# Vytvoření instancí (objektů):
lev1 = Lev("Simba", 5, "Afrika")
slon1 = Slon("Dumbo", 10, 5000)
opice1 = Opice("George", 3, "Šimpanz")
# Použití objektů
print("=== ZOO OOP VERZE ===")
print(lev1.info())
print(f"Zvuk lva: {lev1.dela_zvuk()}")
print(slon1.info())
print(f"Zvuk slona: {slon1.dela_zvuk()}")
print(opice1.info())
print(f"Zvuk opice: {opice1.dela_zvuk()}")




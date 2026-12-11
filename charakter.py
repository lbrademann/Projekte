class Charakter:
    def __init__ (self, name, leben):
        self.name = name
        self.leben= leben

    def status(self):
        print(f"{self.name}, {self.leben}")


class Krieger(Charakter):
    def __init__ (self,name, leben, staerke):
        self.staerke = staerke
        super().__init__(name, leben)

    def angriff(self):
        print(f"{self.name} greift mit {self.staerke} an")
        self.status() 

class Magier(Charakter):
    def __init__ (self,name,leben, mana):
        self.mana = mana
        super().__init__(name, leben)
    def zaubern(self):
        print(f"{self.name} hat soeben {self.mana}")


luca = Krieger("luca", 100, 20)
paul = Magier("paul", 100, 30)
luca.angriff()
paul.zaubern()


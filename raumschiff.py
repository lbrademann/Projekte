class Schiff:
    def __init__ (self,name, kmh, distanz, liste):
        self.name = name
        self.kmh = kmh
        self.distanz = distanz
        self.liste = liste

    def fliegen(self, blackhole):
        self.liste = []
        while self.kmh < 100:
            self.kmh += 2
            self.distanz += self.kmh
            self.liste.append((self.kmh, self.distanz))
            print(self.kmh, self.distanz)

        while self.kmh == 100 and self.distanz < blackhole.horizont:
            self.distanz += self.kmh
            self.liste.append((self.kmh, self.distanz))
            print(self.kmh, self.distanz)

        if self.distanz >= blackhole.horizont:
                self.distanz += self.kmh
                self.liste.append((self.kmh, self.distanz))
                print(f"Horizonz erreicht {self.kmh}{self.distanz}")


        while self.distanz < blackhole.entfernung:
            self.distanz += self.kmh
            self.liste.append((self.kmh, self.distanz))
            print(self.kmh, self.distanz)



        if self.distanz >= blackhole.entfernung:
                print("Angekommen")





class BlackHole:
    def __init__ (self, name, horizont, entfernung):
        self.name = name
        self.horizont = horizont
        self.entfernung = entfernung


schiffe = {
    "orion": Schiff("orion", 2, 0, []),
    "magenta": Schiff("magenta", 5, 0, [])
}
ziele = {
    "gagantua": BlackHole("gagantua", 5000, 7000),
    "osiris": BlackHole("osiris", 10000, 12000)
}


schiff = input("Eingabe:")
ziel = input("Eingabe:")

schiffe[schiff].fliegen(ziele[ziel])
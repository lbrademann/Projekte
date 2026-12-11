class Fitnessstudio:
    def __init__ (self, name, konto):
        self.name = name
        self.konto = konto

    def alle_kurse(self, alle_kurse):
        for kursangebot in alle_kurse.values():
            print(f"KursNr: {kursangebot.kursnummer} {kursangebot.bezeichnung} {kursangebot.trainer} {kursangebot.dauer} Min {kursangebot.preis}€ {kursangebot.max_teilnehmer} {kursangebot.aktuelle_teilnehmer} Verfügbar: {kursangebot.verfügbarkeit}")

    def konto_anzeigen(self):
        print(f"Das Studio besitzt {self.konto}€")

class Kurs:
    def __init__ (self, kursnummer, bezeichnung, trainer, dauer, preis, max_teilnehmer, aktuelle_teilnehmer, verfügbarkeit):
        self.kursnummer = kursnummer
        self.bezeichnung = bezeichnung
        self.trainer = trainer
        self.dauer = dauer
        self.preis = preis
        self.max_teilnehmer = max_teilnehmer
        self.aktuelle_teilnehmer = aktuelle_teilnehmer
        self.verfügbarkeit = verfügbarkeit

class Trainer:
    def __init__ (self, name, klassen, konto, buchungen):
        self.name = name
        self.klassen = klassen
        self.konto = konto
        self.buchungen = buchungen

    def trainer_menu(self, alle_termine):
        while True:
            print("---Trainermenü---")
            print(f"Willkommen {self.name}")
            print("1 - Meine Info")
            print("2 - Meine Klassen")
            print("3 - Mein Konto")
            print("4 - Meine Buchungen")
            print("5 - Beenden")
            auswahl = int(input(""))
            if auswahl > 5 or auswahl < 1:
                print("Das geht nicht")
            if auswahl == 1:
                print(f"Name: {self.name}")
                for anzahl, sportart in enumerate(self.klassen, start = 1):
                    print(anzahl, sportart)
            elif auswahl == 2:
                for name in alle_termine.values():
                    if name.trainer == self.name:
                        print(f"KursNr: {name.kursnummer} {name.bezeichnung} {name.trainer} {name.dauer} Min {name.preis}€ {name.max_teilnehmer} {name.aktuelle_teilnehmer} Verfügbar: {name.verfügbarkeit}")
            elif auswahl == 3:
                print(f"Du hast {self.konto}€")
            elif auswahl == 4:
                for kursnr, teilnehmer in self.buchungen.items():
                    print(kursnr, teilnehmer)
            elif auswahl == 5:
                break
class Mitglied:
    def __init__ (self, name, mitgliedsnummer, guthaben, meine_kurse):
        self.name = name
        self.mitgliedsnummer = mitgliedsnummer
        self.guthaben = guthaben
        self.meine_kurse = meine_kurse

    def mitglied_menu(self):
        while True:
            print("---Fitnessstudio---")
            print(f"Willkommen {self.name}")
            print("1 - Alle Kurse anzeigen")
            print("2 - Kurs suchen")
            print("3 - Kurs buchen")
            print("4 - Kurs stornieren")
            print("5 - Meine Kurse")
            print("6 - Guthaben anzeigen")
            print("7 - Beenden")
            eingabe = int(input(""))
            if eingabe == 1:
                studio.alle_kurse(alle_kurse)
            elif eingabe == 2:
                self.freie_kurse(alle_kurse)
            elif eingabe == 3:
                self.kurs_buchen(self.freie_kurse(alle_kurse), studio, alle_trainer)
            elif eingabe == 4:
                self.stornieren(alle_kurse, studio, alle_trainer)
            elif eingabe == 5:
                self.kurse_anzeigen()
            elif eingabe == 6:
                self.guthaben_anzeigen()
            elif eingabe == 7:
                break

    def freie_kurse(self, alle_kurse):
        eingabe = int(input("Kursnummer eingeben:"))

        if eingabe in alle_kurse:
            if alle_kurse[eingabe].verfügbarkeit == True:
                print(f"Kursnummer: {alle_kurse[eingabe].kursnummer}, {alle_kurse[eingabe].bezeichnung} ist verfügbar")
                return(alle_kurse[eingabe])
            else:
                print("Kurs nicht verfügbar")
        else: 
            print("Kurs nicht gefunden")

    def kurs_buchen(self, suche, studio, alle_trainer):
        if suche == None:
            return
        
        if suche.kursnummer in self.meine_kurse:
            print("Du kannst nur einmal buchen")
            return
        
        if self.guthaben >= suche.preis:
            self.guthaben -= suche.preis
            studio.konto += suche.preis - 5
            alle_trainer[suche.trainer].konto += 5
            alle_trainer[suche.trainer].buchungen[suche.kursnummer] = self.name
            self.meine_kurse[suche.kursnummer] = suche
            suche.aktuelle_teilnehmer += 1
            if suche.aktuelle_teilnehmer == suche.max_teilnehmer:
                suche.verfügbarkeit = False
            print(f"Kursnummer: {suche.kursnummer}, {suche.bezeichnung} ist gebucht")
        else:
            print("Du hast nicht genug Guthaben")

    def stornieren(self, alle_kurse, studio, alle_trainer):
        for  objekt in self.meine_kurse.values():
            print(f"KursNr: {objekt.kursnummer} {objekt.bezeichnung} {objekt.trainer} {objekt.dauer} Min {objekt.preis}€ {objekt.max_teilnehmer} {objekt.aktuelle_teilnehmer}")

        eingabe = int(input("Bitte Kursnummer eingeben zum stornieren"))

        if eingabe in self.meine_kurse:
            alle_kurse[eingabe].aktuelle_teilnehmer -= 1
            alle_kurse[eingabe].verfügbarkeit = True
            self.guthaben += alle_kurse[eingabe].preis
            studio.konto -= alle_kurse[eingabe].preis
            print(f"Kursnummer: {alle_kurse[eingabe].kursnummer}, {alle_kurse[eingabe].bezeichnung} ist storniert")
            del alle_trainer[alle_kurse[eingabe].trainer].buchungen[eingabe]
            del self.meine_kurse[eingabe]
        else:
            print("Den Kurs hast du nicht belegt")

    def kurse_anzeigen(self):
        for objekt in self.meine_kurse.values():
             print(f"KursNr: {objekt.kursnummer} {objekt.bezeichnung} {objekt.trainer} {objekt.dauer} Min {objekt.preis}€ {objekt.max_teilnehmer} {objekt.aktuelle_teilnehmer}")

    def guthaben_anzeigen(self):
        print(f"Du hast noch {self.guthaben}€")

alle_kurse = {
    101: Kurs(101, "Yoga", "Anna", 60, 15, 10, 8, True),
    102: Kurs(102, "Krafttraining", "Peter", 90, 20, 8, 0, True),
    103: Kurs(103, "Spinning", "Lisa", 45, 12, 5, 0, True),
    104: Kurs(104, "Pilates", "Anna", 60, 18, 10, 0, True),
    105: Kurs(105, "Boxen", "Max", 90, 25, 6, 0, True)
}


studio = Fitnessstudio("studio", 1000)

alle_trainer = {
    "Anna": Trainer("Anna", ["Yoga", "Pilates"], 0, {} ),
    "Peter": Trainer("Peter", ["Krafttraining"], 0, {} ),
    "Lisa": Trainer("Lisa", ["Spinning"], 0, {} ),
    "Max": Trainer("Max", ["Boxen"], 0, {} )
}

kunden = {
    "luca": Mitglied("luca", 123, 100, {}),
    "paul": Mitglied("paul", 456, 200, {})
}
while True:
    print("---Login---")
    print("1 = Trainer")
    print("2 = Mitglied")
    wahl = int(input(""))
    if wahl > 2 or wahl < 1:
        print("Nur 1 oder 2!")
    if wahl == 1:
        eingabe = input("Trainername eingeben:")
        if eingabe in alle_trainer:
            alle_trainer[eingabe].trainer_menu(alle_kurse)
        else:
            print("Trainer nicht gefunden")
    elif wahl == 2:
        eingabe = input("Mitgliedsnamen eingeben:")
        if eingabe in kunden:
            kunden[eingabe].mitglied_menu()
        else:
            print("Mitglied nicht gefunden")

from decimal import Decimal

class Bibliothek:
    def __init__ (self, name):
        self.name = name

    def search(self, books):
        choice = input("Insert Title")
        if choice in books:
            print(f"Titel:{books[choice].title}")
            print(f"ISBN: {books[choice].isbn}")
            print(f"Preis: {books[choice].price}$")
            return books[choice]
        for  wert in books.values():
            if choice == str(wert.isbn):
                print(f"Titel:{wert.title}")
                print(f"ISBN: {wert.isbn}")
                print(f"Preis: {wert.price}$")              
                return wert

class Buch:
    def __init__ (self, title, isbn, price):
        self.title = title
        self.isbn = isbn
        self.price = price

class Kunde:
    def __init__ (self, name, wallet, warenkorb):
        self.name = name
        self.wallet = wallet
        self.warenkorb = warenkorb

    def kaufen(self, buch):
        if buch == None:
            print("Nichts gefunden")
        else:
            self.warenkorb.append((buch.title, buch.price))
            print(f"{buch.title} wurde hinzugefügt")

    def warenkorb_anzeigen(self):
        total = 0
        for nummer, (buch, preis) in enumerate(self.warenkorb, start=1):
            print(nummer, buch, preis)
            total += preis
        print(f"Total: {total}$")
        frage = input("Kaufen: 1, Abbruch: 2")
        if frage == "1":
            self.wallet -= total
        elif frage == "2":
            return

        print(self.wallet)

books = {
    "harrypotter": Buch("Harry Potter und der Stein der Weisen", 101, Decimal("14.99")),
    "herrderringe": Buch("Der Herr der Ringe", 102, Decimal("24.99")),
    "hobbit": Buch("Der Hobbit", 103, Decimal("16.00")),
    "dune": Buch("Dune", 104, Decimal("18.00")),
    "eragon": Buch("Eragon", 105, Decimal("15.00")),
    "faust": Buch("Faust I", 106, Decimal("12.50")),
    "diewelle": Buch("Die Welle", 107, Decimal("9.99")),
    "percyjackson": Buch("Percy Jackson – Diebe im Olymp", 108, Decimal("13.00")),
    "derprozess": Buch("Der Prozess", 109, Decimal("11.99")),
    "dieverwandlung": Buch("Die Verwandlung", 110, Decimal("8.00"))

}
benutzer = {
    "luca": Kunde("luca", 50, []),
    "paul": Kunde("paul", 100, [])
}

bibliothek = Bibliothek("bibliothek")

user_choice = input("Welcher Benutzer")
if user_choice in benutzer:
    while True:
        print("----MENÜ----")
        auswahl = int(input("Suche: 1, Kaufen, 2"))
        if auswahl == 1:
            bibliothek.search(books)
        elif auswahl == 2:
            benutzer[user_choice].kaufen(bibliothek.search(books))
        elif auswahl == 3:
            benutzer[user_choice].warenkorb_anzeigen()

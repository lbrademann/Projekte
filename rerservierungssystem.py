import random

tische_belegt = {
    "tisch1": 2,
    "tisch2": 2,
    "tisch3": 4,
    "tisch4": 4,
    "tisch5": 4,
    "tisch6": 6,
    "tisch7": 8,
}

reservierungen = {}
def res():
    resnum = random.randint(1000, 9000)

    personen = int(input("Wie viele Personen?"))
    tag = input("Welcher Tag?")
    uhrzeit = input("Welche Uhrzeit?")

    for tisch_, anzahl in tische_belegt.items():
        if personen == anzahl:
            tische_belegt[tisch_] -= personen
            reservierungen[resnum] = {"tisch": tisch_, 
                                      "tag": tag,
                                      "uhrzeit": uhrzeit,
                                      "personen": personen
            }
            return
            

res()

res()
print(tische_belegt)
print(reservierungen)
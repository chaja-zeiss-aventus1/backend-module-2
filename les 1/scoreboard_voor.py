# Met 60 punten of meer heb je het gehaald.
MINIMALE_SCORE = 60


def check_score(score):
    if score >= MINIMALE_SCORE:
        return "Gehaald"
    else:
        return "Oefenen"


speler = input("Speler? ")
scores = [45, 80, 60]
totaal = 0

for score in scores:
    totaal = totaal + score
    resultaat = check_score(score)
    print(score, resultaat)

print(speler, "Totaal:", totaal)
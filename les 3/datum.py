from datetime import date

geboorte_dag = int(input("Voer je geboortedag in: "))
geboorte_maand = int(input("Voer je geboortemaand in: "))

vandaag = date.today()
verjaardag = date(vandaag.year, geboorte_maand, geboorte_dag)

if verjaardag < vandaag:
    verjaardag = date(vandaag.year + 1, geboorte_maand, geboorte_dag)

dagen_te_gaan = (verjaardag - vandaag).days
dagnaam = verjaardag.strftime("%A")

print(f"Je verjaardag is over {dagen_te_gaan} dagen.")
print(f"Je volgende verjaardag valt op: {dagnaam}.")  
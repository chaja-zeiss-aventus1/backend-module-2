import json

persoon = {"naam": "Joep", "leeftijd": 17, "kleur": "blauw"}

json_tekst = json.dumps(persoon)
print(json_tekst)

persoon_terug = json.loads(json_tekst)
print(persoon_terug)



import math

getal = 4

wortel = math.sqrt(getal)
macht = math.pow(getal, 4)

print("Wortel:", wortel)
print("Vierde macht:", macht)


import turtle

# Teken een vierkant
for i in range(4):
    turtle.forward(100)
    turtle.right(90)

# Ga naar rechts zonder een lijn te tekenen
turtle.penup()
turtle.goto(180, 0)
turtle.pendown()

# Teken een cirkel
turtle.circle(50)

turtle.done()
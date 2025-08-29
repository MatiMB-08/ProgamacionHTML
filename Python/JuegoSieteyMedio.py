import random

pts = 100
tot = 0

print("Bienvenido al juego del 7 y medio")
var = input("¿Quieres carta? s/n: ")

while var != "n" or pts <= 0:
    car = random.randint(1, 12)

    while car in (8, 9):
        car = random.randint(1, 12)

    print("Tu carta es:", car)

    if car in (10, 11, 12):
        car = 0.5

    tot += car
    print("Acumulas:", tot)

    if tot > 7.5:
        var = "n"
    else:
        var = input("¿Quieres continuar? s/n: ")

    if var == "n":
        if tot == 7.5:
            print("¡Enhorabuena, has ganado la partida!")
            pts += 10
        elif tot > 7.5:
            print("Has superado los 7 y medio, has perdido!")
            pts -= 10
        elif 6 <= tot <= 7:
            print("Has sido un poco conservador, ¿no?")
            pts += 5
        elif tot < 6:
            print("Quizás podrías haber arriesgado un poco más...")
            pts -= 5

        print(f"Tienes {pts} puntos")
        var = input("¿Quieres jugar de nuevo? s/n: ")
        if var != "n":
            tot = 0

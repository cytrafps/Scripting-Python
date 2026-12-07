import random

x = random.randint(1, 100)
essai = None

while essai != x:
    essai = int(input("Devine le nombre (entre 1 et 100) : "))
    ecart = abs(essai - x)

    if ecart == 0:
        print("Bravo, tu as trouvé !")
    elif ecart <= 3:
        print("tu brûles")
    elif ecart <= 10:
        print("tu chauffes")
    elif ecart <= 25:
        print("tu refroidis")
    else:
        print("tu gèles")
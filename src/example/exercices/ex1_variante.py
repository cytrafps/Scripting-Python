import random

x = random.randint(1, 100)
essai = None
ancien_ecart = 100

while essai != x:
  essai = int(input("Devine le nombre (entre 1 et 100) : "))
  ecart = abs(x - essai)

  if essai == x:
    print("Bravo, tu as trouvé !")
  elif ecart <= 3:
    print("tu brûles")
  elif ecart >= 40:
    print("tu gèles")
  elif ecart < ancien_ecart:
    print("tu chauffes")
  else:
    print("tu refroidis")

  ancien_ecart = ecart

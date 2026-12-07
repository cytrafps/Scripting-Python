import random

x = random.randint(1, 100)
essai = None

while essai != x:
  essai = int(input("Devine le nombre (entre 1 et 100) : "))

  if essai < x:
    print("plus")
  elif essai > x:
    print("moins")
  else:
    print("Bravo, tu as trouvé !")
#Fait par Baptiste #GOAT
def recherche_dichotomique(tableau, cible):
    tableau = sorted(tableau) 
    debut = 0
    fin = len(tableau) - 1

    while debut <= fin:
        milieu = (debut + fin) // 2
        if tableau[milieu] == cible:
            return milieu
        elif tableau[milieu] < cible:
            debut = milieu + 1
        else:
            fin = milieu - 1

    return -1


liste = [45,78,150,67,319,47,15987,62,378,64]
print(recherche_dichotomique(liste, 64))
print(recherche_dichotomique(liste, 378))

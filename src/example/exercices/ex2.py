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


liste = [42, 7, 19, 3, 25, 8, 61]
print(recherche_dichotomique(liste, 25))
print(recherche_dichotomique(liste, 100))

texte = """Le vent du nord soufflait sur la plaine depuis l'aube. Les champs de blé,
encore verts, ondulaient comme une mer calme sous un ciel gris. Au loin,
la cheminée de l'usine crachait une fumée blanche qui se perdait dans les
nuages. Personne ne pressait le pas : chacun savait que la pluie viendrait
avant midi, et qu'il faudrait attendre le soir pour reprendre le travail."""

alphabet = "abcdefghijklmnopqrstuvwxyz"

accents = {"é": "e", "è": "e", "ê": "e", "ë": "e", "à": "a", "â": "a",
           "î": "i", "ï": "i", "ô": "o", "ù": "u", "û": "u", "ü": "u", "ç": "c"}

texte = texte.lower()

compteur = {}
for caractere in texte:
    if caractere in accents:
        caractere = accents[caractere]
    if caractere in alphabet:
        if caractere in compteur:
            compteur[caractere] = compteur[caractere] + 1
        else:
            compteur[caractere] = 1

maximum = 0
for lettre in compteur:
    if compteur[lettre] > maximum:
        maximum = compteur[lettre]

barre_complete = "■" * 40

choix = input("Affichage par frequence (f) ou alphabetique (a) ? ")

if choix == "a":
    ordre = sorted(compteur)
else:
    ordre = sorted(compteur, key=lambda lettre: compteur[lettre], reverse=True)

for lettre in ordre:
    taille = int(compteur[lettre] * 40 / maximum)
    if taille == 0:
        taille = 1
    print(lettre, barre_complete[:taille], compteur[lettre])
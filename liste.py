# ============ #
#    Listes    #
# ============ #

# Declarer une liste
liste = []
liste = list()
liste = ["A", "B", "C", "D", "E"]

# Operations sur les listes
print(len(liste))
# Ajouter un element a la fin de la liste
liste.append("F")
# Inserer un element a une postion definie dans la liste
liste.insert(1, "G")
# Affichage des elements
print(liste[1]) # premier
print(liste[2:]) # a partir de 2
print(liste[::2]) # par pas de 2

liste_2 = ["AA", "BB", "CC", "DD", "EE"]
# liste.insert(1, liste_2)
# Etendre une liste avec une autre
liste.extend(liste_2)
# Supprime un element de la liste
liste.remove("A")
# Supprime le dernier element et le stocke dans une variable
variable = liste.pop()
# Inverse la liste
liste.reverse()
# Trie la liste
liste.sort()
liste.sort(reverse=True)
sorted(liste)
# min() ; max() ; sum()
# liste.index("A")
# print("A" in liste)

# Parcours de liste
lettres = ["A", "B", "C", "D", "E"]
# Boucle stantard
#for lettre in lettres:
#    print(lettre)
# Boucle avec indice
for index,lettre in enumerate(lettres, start=2):
    print(index, lettre)
# Creer une chaine a partir de la liste
jointure = ", ".join(lettres)
print(jointure)
# Cree une liste a partir d'une chaine
csv = "A;B;C;D"
liste_csv = csv.split(";")
print(liste_csv)

# ============ #

# Une liste est un objet "mutable" i.e on peut la modifier
liste_1 = [1, 2, 3, 4, 5]
liste_2 = [250, "Python", True]

## Methodes de listes

liste_1.append(5)
print(liste_1)
liste_1.extend([10, 25, 15])
print(liste_1)
liste_1.remove(5)
print(liste_1)

# Slices
liste_3 = [
    "utilisateur_01",
    "utilisateur_02",
    "utilisateur_03",
    "utilisateur_04",
    "utilisateur_05"
]
print(liste_3[1:2])
print(liste_3[::2]) # Par pas de 2

## Méthodes de d'index / de tri

employes = ["Carlos", "Max", "Martine", "Patrick", "Alex", "Max"]
resultat = employes.index("Max")
#resultat = employes.count("Max")
#employes.sort() # Ne renvoie rien
employes = sorted(employes)
employes.reverse()
print(employes)

## Enlever des elements

element = employes.pop(-1)
print(element)
print(employes)
employes.clear()
print(employes)

## Joindre des elements

employes = ["Carlos", "Max", "Martine", "Patrick", "Alex", "Max"]
#resultat = "_".join(employes)
resultat = "\n".join(employes)
print(resultat)

## Separer une chaine de caracteres en differents elements

courses = "Riz, Pommes, Lait, Salade, Saumon, Beurre"
courses = courses.split(", ")
print(courses)

# Listes imbriquées
liste_4 = ["Python", ["Java", "C++", ["C"]], ["Ruby"]]
print(liste_4[1][-1][0])
print(liste_4[1][0:2])

# Longueur de chaine / liste
print(len("Python"))
print(len([1, 2, 3]))

# Agregats
print(round(2.2))
print(min([1, 2, 3]))
print(max([1, 2, 3]))
print(sum([10, 10, 10]))
print(list(range(2, 5)))
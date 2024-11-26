import random


import random

def getRandomList(taille, mn, mx):

    if taille < 0:
        raise ValueError("La taille de la liste doit être positive.")
    if mn > mx:
        raise ValueError("La valeur minimale ne peut pas être supérieure à la valeur maximale.")

    return [random.randint(mn, mx) for _ in range(taille)]


def compter(lst, elmt):

    compteur = 0

    for element in lst:

        if element == elmt:
            compteur += 1

    return compteur



liste = [1, 2, 3, 4, 2, 2, 5]
element = 2
resultat = compter(liste, element)
print(f"L'élément {element} apparaît {resultat} fois dans la liste.")


def contient (lst, elmt):
    for element in lst:
        if element == elmt:
            return True
    return False

def firstIndexOf (lst, elmt):
    for index,element in enumerate(lst):
        if element == elmt:
            return index
    return -1

def lastIndexOf(lst, elmt):

    for index in range(len(lst) - 1, -1, -1):  # Parcours de la liste en sens inverse
        if lst[index] == elmt:
            return index
    return -1


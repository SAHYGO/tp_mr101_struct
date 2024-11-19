import random


import random

def getRandomList(taille, mn, mx):

    if taille < 0:
        raise ValueError("La taille de la liste doit être positive.")
    if mn > mx:
        raise ValueError("La valeur minimale ne peut pas être supérieure à la valeur maximale.")

    return [random.randint(mn, mx) for _ in range(taille)]


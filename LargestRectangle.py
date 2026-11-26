#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'largestRectangle' function below.
#
# The function is expected to return a LONG_INTEGER.
# The function accepts INTEGER_ARRAY h as parameter.
#

def largestRectangle(h):
    # Agregamos un 0 al final para vaciar la pila cuando termine el recorrido
    alturas = h + [0]
    pila = []  # Guarda los índices de los edificios en orden creciente de altura
    area_maxima = 0

    for i in range(len(alturas)):
        # Si el edificio actual es más bajo que el último guardado,
        # cerramos ese rectángulo y calculamos su área máxima posible
        while pila and alturas[i] < alturas[pila[-1]]:
            altura = alturas[pila.pop()]

            # Si la pila quedó vacía, el rectángulo se extiende desde el inicio, indice 0
            # Si no, se extiende desde después del índice que quedó en el tope hasta i - 1
            if not pila:
                ancho = i
            else:
                ancho = i - pila[-1] - 1

            area = altura * ancho
            if area > area_maxima:
                area_maxima = area

        # Guardamos el índice actual en la pila para evaluarlo más adelante
        pila.append(i)

    return area_maxima

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    n = int(input().strip())

    h = list(map(int, input().rstrip().split()))

    result = largestRectangle(h)

    fptr.write(str(result) + '\n')

    fptr.close()

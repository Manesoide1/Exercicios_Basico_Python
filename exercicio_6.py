def main ():
    global distancia_x, distancia_y
    tupla1 = (2,3)
    tupla2 = (5,7)

    if tupla1[0] <= tupla2[0]:
        distancia_x = tupla1[0] - tupla2[0]
    elif tupla1[0] > tupla2[0]:
        distancia_x = tupla2[0] - tupla1[0]

    if tupla1[1] <= tupla2[1]:
        distancia_y = tupla1[1] - tupla2[1]
    elif tupla1[1] > tupla2[1]:
        distancia_y = tupla2[1] - tupla1[1]

    distancia_euclidiana = (distancia_x**2 + distancia_y**2)**0.5

    print(distancia_euclidiana)
main()
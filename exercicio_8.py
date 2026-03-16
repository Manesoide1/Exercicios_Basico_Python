def estatisticas (*numeros):
    print(f"Media dos valores: {sum(numeros)/len(numeros)}")
    print(f"Maior valor: {max(numeros)}")
    print(f"Menor valor: {min(numeros)}")

estatisticas(1,2,3,4,5,6,7,8,9,10)
numeros = [1,51,67,514,51,6,8,9,31,6,23,6,71, 51, 1 ,2 , 14114, 61204, 165]
contador_pares = 0
contador_impares = 0

for i in range(len(numeros)):
    if numeros[i]%2 == 0:
        contador_pares += 1
    else:
        contador_impares += 1

print(f"hay {contador_pares} pares y {contador_impares} impares en total")

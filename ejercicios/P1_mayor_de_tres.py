# P-1: Encontrar el mayor de tres numeros

print("=== MAYOR DE TRES NUMEROS ===")

numero1 = int(input("Ingrese el primer numero: "))
numero2 = int(input("Ingrese el segundo numero: "))
numero3 = int(input("Ingrese el tercer numero: "))

if numero1 == numero2 and numero2 == numero3:
    print("Los tres numeros son iguales.")
else:
    mayor = max(numero1, numero2, numero3)
    print("El numero mayor es:", mayor)
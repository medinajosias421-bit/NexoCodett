
# P-3: Promedio de calificaciones

print("=== PROMEDIO DE CALIFICACIONES ===")

n = int(input("Cuantas calificaciones desea ingresar? "))

while n <= 0:
    print("Ingrese una cantidad mayor que cero.")
    n = int(input("Cuantas calificaciones desea ingresar? "))

suma = 0
aprobadas = 0

for i in range(1, n + 1):
    nota = float(input(f"Ingrese la calificacion {i}: "))

    suma += nota

    if nota >= 6.0:
        aprobadas += 1

promedio = suma / n

print("\n=== RESULTADOS ===")
print("Promedio:", promedio)
print("Cantidad de notas iguales o mayores a 6.0:", aprobadas)

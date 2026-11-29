# P-2: Calculadora de tarifas por edad

print("=== CALCULO DE TARIFAS ===")

edad = int(input("Ingrese su edad: "))
tarifa = float(input("Ingrese el precio de la tarifa: "))

if edad < 0 or tarifa < 0:
    print("Error: ingrese valores validos.")
elif edad < 5:
    print("Entrada gratuita.")
elif edad <= 17:
    print("Debe pagar:", tarifa * 0.50)
elif edad <= 64:
    print("Debe pagar:", tarifa)
else:
    print("Debe pagar:", tarifa * 0.60)

# P-4: Validacion de clave secreta

print("=== VALIDACION DE CLAVE ===")

clave_correcta = "1234"
intentos = 0
acceso = False

while intentos < 3:
    clave = input("Ingrese la clave secreta: ")

    if clave == clave_correcta:
        print("Acceso Concedido")
        acceso = True
        break
    else:
        intentos += 1
        print("Clave incorrecta.")
        print("Intentos restantes:", 3 - intentos)

if not acceso:
    print("Cuenta Bloqueada")

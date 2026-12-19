import re
from getpass import getpass

def evaluar_password(password):
    criterios = {
        "Minimo 12 caracteres": len(password) >= 12,
        "Letras mayusculas": bool(re.search(r"[A-Z]", password)),
        "Letras minusculas": bool(re.search(r"[a-z]", password)),
        "Numeros": bool(re.search(r"[0-9]", password)),
        "Caracteres especiales": bool(
            re.search(r"[^a-zA-Z0-9]", password)
        )
    }

    puntaje = sum(criterios.values())

    print("\nResultado de evaluacion:")

    for criterio, cumple in criterios.items():
        estado = "OK" if cumple else "NO CUMPLE"
        print(f"{criterio}: {estado}")

    if puntaje <= 2:
        print("\nSeguridad: DEBIL")
    elif puntaje <= 4:
        print("\nSeguridad: MEDIA")
    else:
        print("\nSeguridad: ALTA SEGUN CRITERIOS BASICOS")

if __name__ == "__main__":
    print("Cybersecurity Tools v1.0")
    password = getpass("Ingrese una contrasena de prueba: ")
    evaluar_password(password)

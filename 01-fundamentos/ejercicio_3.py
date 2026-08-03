# Ejercicio 3 — Rango de edad 🟡
# Clasifica una edad usando comparaciones encadenadas y if/elif/else.

# Tu código aquí:
edad = input("Ingresa la edad: ")
edad = int(edad)
if edad < 0 or edad >= 120:
    print("Edad invalida")
elif 0 <= edad <= 12:
    print("niño")
elif 13 <= edad <= 17:
    print("adolescente")
elif 18 <= edad <= 64:
    print("adulto")
else:
    print("adulto mayor")
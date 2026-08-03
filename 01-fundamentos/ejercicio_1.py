# Ejercicio 1 — Calculadora de propina 🟢
# Pide la cuenta y el % de propina, calcula propina y total.
# Recuerda: input() devuelve str, tendrás que castear.

# Tu código aquí:
cuenta = input("Total de la cuenta")
propina = input("Ingresa la propina")

cuenta = int(cuenta)
propina = int(propina)

print(f"Cuenta: {cuenta}")
print(f"Propina (%): {propina}")
resultPropina = cuenta * (propina / 100)
print(f"Propina: ${resultPropina}")
precio = cuenta + resultPropina
print(f"Total a pagar: ${precio}")



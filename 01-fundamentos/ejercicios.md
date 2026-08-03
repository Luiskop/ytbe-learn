# 01 — Ejercicios de fundamentos

> Resuelve cada uno en su archivo `.py`. No te doy la solución: inténtalo, lo reviso y te doy feedback. Corre cada archivo con `python 01-fundamentos\ejercicio_N.py`.

---

## Ejercicio 1 — Calculadora de propina 🟢
Archivo: `ejercicio_1.py`

Pide al usuario el **total de la cuenta** y el **porcentaje de propina** (con `input`). Calcula e imprime:
- La propina.
- El total final (cuenta + propina).

**Cuidado:** `input()` devuelve `str`. Vas a tener que castear.

Salida esperada (ejemplo):
```
Cuenta: 100
Propina (%): 15
Propina: $15.0
Total a pagar: $115.0
```

---

## Ejercicio 2 — ¿Par o impar? sin `if` largo 🟡
Archivo: `ejercicio_2.py`

Pide un número entero e imprime si es `"par"` o `"impar"`. 

Reto extra: hazlo en **una sola línea de print** usando el operador módulo `%` y una **expresión condicional** (busca "ternario en Python": `valor_si_true if condicion else valor_si_false`).

---

## Ejercicio 3 — Rango de edad con comparación encadenada 🟡
Archivo: `ejercicio_3.py`

Pide una edad y clasifica usando **comparaciones encadenadas** (`0 <= x <= 100`):
- < 0 o > 120 → `"edad inválida"`
- 0–12 → `"niño"`
- 13–17 → `"adolescente"`
- 18–64 → `"adulto"`
- 65+ → `"adulto mayor"`

Usa `if / elif / else`.

---

## Ejercicio 4 — Formateo de factura 🟡
Archivo: `ejercicio_4.py`

Tienes estos datos fijos (decláralos como variables):
```python
producto = "Teclado mecánico"
precio = 1299.5
cantidad = 3
```

Imprime con **f-strings** una mini factura así:
```
Producto: Teclado mecánico
Precio unitario: $1,299.50
Cantidad: 3
TOTAL: $3,898.50
```
Pista: usa `:.2f` para 2 decimales y `:,` para separador de miles. Puedes combinarlos: `:,.2f`.

---

## Ejercicio 5 — Truthiness en acción 🔴
Archivo: `ejercicio_5.py`

Pide un nombre con `input()`. Si el usuario **no escribe nada** (solo Enter), imprime `"Nombre vacío, usando 'Invitado'"` y usa `"Invitado"`. Si escribe algo, salúdalo.

**Regla:** NO uses `len(nombre) == 0`. Aprovecha la **truthiness** del string vacío (`if nombre:`).

---

Cuando termines uno (o todos), dime y los reviso. 💪

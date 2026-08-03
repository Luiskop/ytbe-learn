# 02 — Control de flujo (modo express) ⚡

> Vienes de Java/C++. Los `if` ya los dominas. Aquí va el **diff** de Python en bucles y cosas que en Odoo verás todo el tiempo.

---

## 1) `for` en Python ≠ `for` de Java/C++

En Java haces `for (int i = 0; i < 10; i++)`. En Python el `for` **recorre una secuencia** (iterable):

```python
for letra in "hola":
    print(letra)          # h, o, l, a (una por línea)

for num in [10, 20, 30]:
    print(num)
```

Si necesitas repetir N veces o generar números, usas **`range()`**:

```python
for i in range(5):        # 0, 1, 2, 3, 4
    print(i)

for i in range(2, 8):     # 2, 3, 4, 5, 6, 7
    print(i)

for i in range(0, 10, 2): # 0, 2, 4, 6, 8  (de 2 en 2)
    print(i)
```

`range(5)` **no crea una lista** en memoria (es un generador lazy). Para una lista: `list(range(5))`.

---

## 2) `while` — igual de concepto, cuidado con el infinito

```python
intentos = 0
while intentos < 3:
    print("intento", intentos)
    intentos += 1
```

Patrón común en menús y validación de input:

```python
while True:
    respuesta = input("¿Continuar? (s/n): ")
    if respuesta == "n":
        break
```

---

## 3) `break` y `continue`

- **`break`** → sale del bucle de golpe.
- **`continue`** → salta al siguiente ciclo (como en Java).

```python
for n in range(10):
    if n == 5:
        break       # se detiene en 5
    print(n)

for n in range(5):
    if n == 2:
        continue    # salta el 2
    print(n)        # 0, 1, 3, 4
```

---

## 4) `for/else` — esto NO existe en Java

El `else` del `for` corre **solo si el bucle NO se rompió con `break`**:

```python
for n in [2, 4, 6, 8]:
    if n % 2 != 0:
        print("hay impar")
        break
else:
    print("todos pares")    # ← se ejecuta porque no hubo break
```

Útil para buscar algo en una lista: si lo encuentras, `break`; si terminas sin `break`, el `else` te dice "no lo encontré".

---

## 5) `enumerate()` — índice + valor sin contador manual

En Java harías `i++` aparte. En Python:

```python
frutas = ["manzana", "pera", "uva"]
for i, fruta in enumerate(frutas):
    print(i, fruta)
# 0 manzana
# 1 pera
# 2 uva
```

`enumerate(frutas, start=1)` empieza en 1 si quieres.

---

## 6) `in` — pertenencia

```python
if "a" in "casa":
    print("tiene a")

if 5 in [1, 3, 5, 7]:
    print("está en la lista")
```

En Odoo verás mucho `if campo in record` y `for line in order.order_line`.

---

## TL;DR
- `for x in cosa` recorre iterables; `range()` para números.
- `while True` + `break` para menús y validación.
- `for/else` = "no encontré nada" sin bandera extra.
- `enumerate()` para índice + valor.
- `in` para pertenencia.

👉 A `ejercicios.md`. Corre con `py 02-control-flujo\ejercicio_N.py`.

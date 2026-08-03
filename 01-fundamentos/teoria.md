# 01 — Fundamentos (modo express para quien ya programa) ⚡

> Vienes de Java/C++/JS. No te voy a explicar qué es una variable. Esto es **el diff**: lo que Python hace distinto y dónde se cae la gente que viene de lenguajes con llaves y tipos.

---

## 0) Lo primero: correr un `.py` en la terminal

Esto es lo que te faltaba. En la terminal (PowerShell), te paras en la carpeta del archivo y corres:

```powershell
python 01-fundamentos\ejercicio_1.py
```

O si ya estás dentro de la carpeta:

```powershell
cd 01-fundamentos
python ejercicio_1.py
```

Truco: en VS Code / Cursor puedes abrir el archivo y darle al botón ▶ (Run), pero **aprende el comando**, porque en Odoo vas a vivir en la terminal.

> Si `python` no responde, prueba `py` en Windows: `py ejercicio_1.py`.

---

## 1) No hay llaves ni `;` — manda la indentación

En Java escribes `{ }`. En Python el **bloque se define por la sangría** (4 espacios). Punto y coma: no se usa.

```python
if edad >= 18:
    print("mayor")      # 4 espacios = dentro del if
    print("puede votar")
print("fuera del if")    # sin sangría = fuera
```

Un espacio mal puesto = `IndentationError`. Es la causa #1 de errores cuando vienes de Java.

---

## 2) Tipado dinámico (pero fuerte)

No declaras el tipo. La variable es una etiqueta que apunta a un objeto.

```python
x = 25        # int
x = "hola"    # ahora str, sin drama
```

**Dinámico** (no declaras tipo) pero **fuerte** (no mezcla a lo loco):

```python
"edad: " + 25      # ❌ TypeError. Java/JS te perdonarían cosas; Python no.
"edad: " + str(25) # ✅
```

Tipos que usarás siempre: `int`, `float`, `str`, `bool`, `None` (el equivalente a `null`).

Ojo con `bool`: `True` y `False` van **con mayúscula inicial**. `None`, también.

---

## 3) `input()` SIEMPRE devuelve `str`

Esta es la trampa clásica:

```python
edad = input("Tu edad: ")   # edad es "25" (texto), aunque escribas 25
edad + 1                     # ❌ TypeError
int(edad) + 1               # ✅ casteas a int primero
```

Casting: `int(x)`, `float(x)`, `str(x)`, `bool(x)`.

---

## 4) Operadores con sabor a Python

| Operador | Qué hace                  | Ejemplo        |
| -------- | ------------------------- | -------------- |
| `/`      | división **real**         | `7 / 2 → 3.5`  |
| `//`     | división **entera**       | `7 // 2 → 3`   |
| `%`      | módulo (resto)            | `7 % 2 → 1`    |
| `**`     | potencia                  | `2 ** 10 → 1024` |

Lógicos: **`and` / `or` / `not`** (no `&&`, `||`, `!`).

Comparaciones encadenadas (esto en Java no se puede y es oro):

```python
if 0 <= nota <= 100:
    print("nota válida")
```

---

## 5) f-strings (mejor que el `String.format` de Java)

```python
nombre = "Luis"
edad = 25
print(f"Hola {nombre}, tendrás {edad + 1}")     # interpola expresiones
print(f"{3.14159:.2f}")                          # → 3.14  (2 decimales)
print(f"{1000000:,}")                            # → 1,000,000
print(f"{nombre=}")                              # → nombre='Luis'  (debug rápido)
```

---

## 6) Truthiness (clave para escribir Python idiomático)

En `if`, muchos valores cuentan como falsos sin necesidad de comparar:

**Falsy:** `0`, `0.0`, `""`, `[]`, `{}`, `()`, `None`, `False`.
**Todo lo demás es truthy.**

```python
nombre = ""
if nombre:                 # en vez de: if len(nombre) > 0
    print("hay nombre")
else:
    print("vacío")         # ← entra aquí
```

---

## TL;DR
- Sangría = bloques. Nada de `{}` ni `;`.
- Tipado dinámico pero fuerte: castea cuando mezcles.
- `input()` da `str` siempre.
- `and/or/not`, `//`, `%`, `**`, comparaciones encadenadas.
- f-strings con formato (`:.2f`, `:,`, `=`).
- Aprovecha truthiness para `if` limpios.

👉 Ahora a `ejercicios.md`. Escribe tú el código en los `ejercicio_N.py`.

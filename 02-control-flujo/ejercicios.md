# 02 — Ejercicios de control de flujo

> Corre cada uno con `py 02-control-flujo\ejercicio_N.py`. Sin atajos de librerías externas; solo lo que ya sabes + lo de `teoria.md`.

---

## Ejercicio 1 — Suma del 1 al N 🟡
Archivo: `ejercicio_1.py`

Pide un entero `N` (≥ 1) y calcula la suma `1 + 2 + 3 + ... + N` usando un **`for`** con `range()`.

Imprime: `La suma del 1 al N es: X`

Ejemplo con N=5 → `La suma del 1 al N es: 15`

**Prohibido:** usar la fórmula `N*(N+1)/2`. Queremos el bucle.

---

## Ejercicio 2 — FizzBuzz 🟡
Archivo: `ejercicio_2.py`

Pide un número `N` e imprime del **1 al N** (uno por línea):
- múltiplo de 3 y de 5 → `FizzBuzz`
- solo de 3 → `Fizz`
- solo de 5 → `Buzz`
- si no → el número tal cual

Ejemplo con N=15, las primeras líneas:
```
1
2
Fizz
4
Buzz
Fizz
7
...
```

---

## Ejercicio 3 — Contador de vocales 🟡
Archivo: `ejercicio_3.py`

Pide un texto y cuenta cuántas **vocales** tiene (`a, e, i, o, u`, mayúsculas o minúsculas).

Imprime: `El texto tiene X vocales`

**Regla:** recorre el string con un `for` carácter por carácter. **No uses** `.count()` ni expresiones regulares.

---

## Ejercicio 4 — Validador de contraseña 🔴
Archivo: `ejercicio_4.py`

Pide una contraseña en un **`while`** hasta que sea válida. Reglas:
- mínimo **8 caracteres**
- debe tener **al menos un dígito** (0-9)

Si no cumple, imprime qué le falta y vuelve a pedir. Cuando sea válida, imprime `"Contraseña aceptada"`.

Pista: recorre el string con `for` para buscar un dígito, o usa `char.isdigit()`.

---

## Ejercicio 5 — Menú interactivo 🔴
Archivo: `ejercicio_5.py`

Menú en bucle con `while True`:

```
--- MENÚ ---
1. Saludar
2. Calcular cuadrado
3. Salir
Elige una opción:
```

- **1:** pide un nombre y saluda (`Hola, {nombre}`)
- **2:** pide un número e imprime su cuadrado
- **3:** imprime `Hasta luego` y **sale del programa** (`break`)
- Opción inválida: `Opción no válida` y vuelve a mostrar el menú

---

## Ejercicio 6 — Buscar en lista (con for/else) 🔴
Archivo: `ejercicio_6.py`

Tienes esta lista fija:

```python
productos = ["Teclado", "Mouse", "Monitor", "Webcam", "Audífonos"]
```

Pide al usuario un nombre de producto y búscalo con un `for`. Si lo encuentras, imprime `"Encontrado en posición X"` (X = índice, empieza en 0). Si **no** está, imprime `"Producto no encontrado"`.

**Regla:** usa **`for/else`** (el `else` del `for`, no un `if/else` aparte). Pista: `enumerate()`.

---

Cuando termines uno (o varios), dime y los reviso. 💪

# Fundamentos de Python

## Descripción general

En esta actividad se realizaron diferentes ejercicios en Python con el objetivo de aprender y practicar conceptos fundamentales de programación.

Los ejercicios fueron desarrollados de forma progresiva, comenzando con Programación Orientada a Objetos, continuando con el concepto de encapsulación y finalmente realizando un proyecto integrador donde se aplican listas, tuplas, diccionarios y funciones.

Los ejercicios realizados son:

1. Cuenta Bancaria y Encapsulación.
2. Gestión de Biblioteca.
3. Sistema de Préstamos de Equipos.

Durante el desarrollo de las actividades se trabajaron los siguientes conceptos:

- Variables.
- Tipos de datos.
- Condicionales.
- Ciclos.
- Funciones.
- Listas.
- Tuplas.
- Diccionarios.
- Diccionarios anidados.
- Clases.
- Objetos.
- Atributos.
- Métodos.
- Constructores.
- Encapsulación.
- Propiedades.
- Setter.
- Validación de datos.
- Manejo de errores.
- Menús interactivos.

El objetivo principal fue comprender estos conceptos mediante ejercicios prácticos y desarrollar una mejor lógica de programación.

---

# Estructura del proyecto

La estructura utilizada para organizar las actividades es la siguiente:

```text
FUNDAMENTOS DE PYTHON
│
├── Proyecto_integrador
│   └── sistema_prestamos_equipos.py
│
├── Taller_Clases_POO_Biblioteca
│   ├── encapsulacion_cuenta_bancaria.py
│   └── gestion_biblioteca.py
│
└── README.md
```

Cada archivo corresponde a una actividad diferente.

---

# 1. Cuenta Bancaria y Encapsulación

## Archivo

```text
Taller_Clases_POO_Biblioteca/encapsulacion_cuenta_bancaria.py
```

## Descripción

En esta actividad se creó una clase llamada `CuentaBancaria` con el objetivo de aprender y aplicar el concepto de encapsulación en Python.

La clase representa una cuenta bancaria que contiene información sobre el titular y el saldo.

El programa permite:

- Consultar el titular de la cuenta.
- Consultar el saldo.
- Realizar depósitos.
- Realizar retiros.
- Controlar que el saldo no sea negativo.
- Validar que las cantidades utilizadas en las operaciones sean correctas.

La idea principal del ejercicio es controlar el acceso y modificación de los datos internos de la clase.

---

## Objetivo

El objetivo de este ejercicio es comprender cómo funciona la encapsulación en Programación Orientada a Objetos.

La encapsulación permite proteger los datos internos de una clase y establecer reglas para controlar cómo se pueden consultar o modificar.

En este caso se utiliza para proteger principalmente el saldo de la cuenta bancaria.

---

## Conceptos utilizados

En este ejercicio se aplicaron los siguientes conceptos:

- Clases.
- Objetos.
- Atributos.
- Métodos.
- Constructor `__init__`.
- `self`.
- Encapsulación.
- Atributos internos.
- `@property`.
- Setter.
- Validaciones.
- `ValueError`.
- Valores booleanos `True` y `False`.

---

## Clase CuentaBancaria

La clase principal del ejercicio es `CuentaBancaria`.

```python
class CuentaBancaria:
```

Esta clase permite representar una cuenta bancaria mediante un objeto.

Los atributos principales son:

```python
_titular
_saldo
```

El guion bajo al comienzo indica que estos atributos son internos de la clase y que su acceso debe ser controlado.

---

## Constructor

La clase utiliza el constructor `__init__`:

```python
def __init__(self, titular, saldo=0):
    self._titular = titular
    self._saldo = saldo
```

El constructor se ejecuta automáticamente cuando se crea un objeto.

Recibe dos datos:

- `titular`: nombre de la persona propietaria de la cuenta.
- `saldo`: dinero inicial de la cuenta.

El saldo tiene un valor por defecto de `0`.

Por ejemplo:

```python
cuenta = CuentaBancaria("Sebastian")
```

En este caso el saldo inicial será `0`.

También se puede indicar un saldo inicial:

```python
cuenta = CuentaBancaria("Sebastian", 100000)
```

En este caso la cuenta comienza con un saldo de `100000`.

---

## Propiedad titular

El titular debe poder consultarse, pero no modificarse.

Para esto se utiliza `@property`:

```python
@property
def titular(self):
    return self._titular
```

Esto permite consultar el titular de la siguiente manera:

```python
print(cuenta.titular)
```

No se creó un setter para esta propiedad, por lo que el titular funciona como una propiedad de solo lectura.

Esto significa que se puede consultar, pero no modificar mediante:

```python
cuenta.titular = "Otro nombre"
```

---

## Propiedad saldo

El saldo sí puede consultarse y modificarse, pero de forma controlada.

Para consultar el saldo se utiliza:

```python
@property
def saldo(self):
    return self._saldo
```

Esto permite realizar:

```python
print(cuenta.saldo)
```

Para modificar el saldo se utiliza un setter:

```python
@saldo.setter
def saldo(self, nuevo_saldo):
    if nuevo_saldo < 0:
        raise ValueError("El saldo no puede ser negativo")

    self._saldo = nuevo_saldo
```

El setter permite validar el nuevo valor antes de modificar el saldo.

---

## Validación del saldo

Una de las principales reglas del ejercicio es que el saldo no puede ser negativo.

Por eso se utiliza:

```python
if nuevo_saldo < 0:
    raise ValueError("El saldo no puede ser negativo")
```

Si se intenta hacer:

```python
cuenta.saldo = -5000
```

Python genera un error:

```text
ValueError: El saldo no puede ser negativo
```

Esto evita que la cuenta tenga un saldo incorrecto.

---

## Método depositar()

El método `depositar()` permite aumentar el saldo de la cuenta.

```python
def depositar(self, cantidad):
    if cantidad > 0:
        self._saldo += cantidad
        return True

    return False
```

Primero se comprueba que la cantidad sea positiva.

Si la cantidad es válida:

```python
self._saldo += cantidad
```

aumenta el saldo.

Después devuelve `True` para indicar que la operación fue exitosa.

Si la cantidad no es válida devuelve `False`.

Por ejemplo:

```python
cuenta.depositar(50000)
```

Si la operación es correcta:

```text
True
```

---

## Método retirar()

El método `retirar()` permite disminuir el saldo.

```python
def retirar(self, cantidad):
    if cantidad > 0 and cantidad <= self._saldo:
        self._saldo -= cantidad
        return True

    return False
```

Antes de realizar el retiro se verifican dos condiciones:

1. La cantidad debe ser mayor que cero.
2. La cuenta debe tener suficiente dinero.

Si ambas condiciones se cumplen, se realiza el retiro y se devuelve `True`.

Si alguna condición no se cumple, devuelve `False`.

---

## Ejemplo de funcionamiento

Un ejemplo de ejecución puede ser:

```text
Titular: Sebastian
Saldo inicial: 100000

Realizando depósito de 50000...

Depósito realizado correctamente.
Saldo actual: 150000

Realizando retiro de 30000...

Retiro realizado correctamente.
Saldo actual: 120000
```

Si se intenta establecer un saldo negativo:

```text
Intentando establecer saldo negativo...

ValueError: El saldo no puede ser negativo
```

---

## Dificultades encontradas

La principal dificultad de este ejercicio fue comprender el concepto de encapsulación.

También fue necesario comprender:

- Para qué sirve `@property`.
- Para qué sirve un setter.
- Cómo controlar la modificación de un atributo.
- Cómo utilizar `ValueError`.
- Cómo validar los datos antes de realizar una operación.

Al principio no entendía por qué era necesario utilizar propiedades si podía acceder directamente a los atributos.

---

## Cómo solucioné las dificultades

Para comprender mejor el funcionamiento realicé diferentes pruebas.

Primero probé consultar el titular y el saldo.

Después realicé depósitos y retiros con diferentes cantidades.

También intenté establecer un saldo negativo para observar qué ocurría.

Al realizar estas pruebas pude entender que la encapsulación permite controlar los datos internos de una clase y evitar valores incorrectos.

---

## Aprendizajes

Con esta actividad aprendí que la encapsulación permite proteger los datos de una clase.

También aprendí que `@property` permite crear una forma controlada de acceder a un atributo y que un setter permite validar los datos antes de modificarlos.

Además, comprendí que los métodos pueden devolver `True` o `False` para indicar si una operación se realizó correctamente.

---

## Evidencia de ejecución

### Validación del saldo
![Imagen cuenta bancaria](/Imagenes/Img_cuenta.png)

---

## Reflexión personal

Este ejercicio me ayudó a comprender mejor la Programación Orientada a Objetos y especialmente el concepto de encapsulación.

Al principio me parecía complicado entender para qué servían las propiedades y los setter, pero al realizar las pruebas pude entender que sirven para controlar los datos de una clase.

También aprendí que no siempre es conveniente permitir que los atributos sean modificados directamente, especialmente cuando existen reglas que deben cumplirse.

Considero que este ejercicio fue importante porque me permitió aprender una forma más organizada de trabajar con los datos de los objetos.

---

# 2. Gestión de Biblioteca

## Archivo

```text
Taller_Clases_POO_Biblioteca/gestion_biblioteca.py
```

## Descripción

En esta actividad se desarrolló un programa sencillo de Gestión de Biblioteca utilizando Programación Orientada a Objetos.

El objetivo principal fue practicar la creación de clases y objetos.

Para representar los libros se creó una clase llamada `Libro`.

Cada libro contiene información sobre:

- Título.
- Autor.
- Número de páginas.

A partir de la clase se pueden crear diferentes objetos que representan libros distintos.

---

## Objetivo

El objetivo de este ejercicio es comprender los conceptos básicos de Programación Orientada a Objetos.

Principalmente se busca aprender:

- Qué es una clase.
- Qué es un objeto.
- Qué son los atributos.
- Qué son los métodos.
- Cómo funciona un constructor.
- Para qué se utiliza `self`.

---

## Conceptos utilizados

En este ejercicio se trabajaron:

- Clases.
- Objetos.
- Atributos.
- Métodos.
- Constructor `__init__`.
- `self`.
- Parámetros.
- F-strings.
- Programación Orientada a Objetos.

---

## Clase Libro

La clase principal es:

```python
class Libro:
```

Esta clase funciona como una plantilla para crear diferentes libros.

El constructor recibe los datos necesarios:

```python
def __init__(self, titulo, autor, paginas):
    self.titulo = titulo
    self.autor = autor
    self.paginas = paginas
```

---

## Constructor `__init__`

El método `__init__` es el constructor de la clase.

Se ejecuta automáticamente cuando se crea un objeto.

Recibe:

- `titulo`.
- `autor`.
- `paginas`.

Por ejemplo:

```python
libro1 = Libro(
    "Ensayo sobre la ceguera",
    "José Saramago",
    352
)
```

Cuando se crea este objeto, sus atributos quedan almacenados con la información indicada.

---

## Atributos

La clase `Libro` tiene tres atributos principales.

### Título

```python
self.titulo = titulo
```

Almacena el nombre del libro.

### Autor

```python
self.autor = autor
```

Almacena el nombre del autor.

### Páginas

```python
self.paginas = paginas
```

Almacena el número de páginas.

---

## Creación de objetos

A partir de la clase se pueden crear varios libros.

Por ejemplo:

```python
libro1 = Libro(
    "Ensayo sobre la ceguera",
    "José Saramago",
    352
)

libro2 = Libro(
    "Ensayo sobre la lucidez",
    "José Saramago",
    368
)

libro3 = Libro(
    "Cien años de soledad",
    "Gabriel García Márquez",
    417
)
```

Aunque los tres objetos utilizan la misma clase, cada uno tiene sus propios datos.

---

## Diferencia entre clase y objeto

La clase `Libro` puede entenderse como una plantilla.

El objeto es un elemento creado utilizando esa plantilla.

Por ejemplo:

```text
Clase:
Libro

Objetos:
libro1
libro2
libro3
```

Los tres objetos tienen la misma estructura, pero contienen información diferente.

---

## Método mostrar_info()

La clase utiliza un método para mostrar la información del libro.

Por ejemplo:

```python
def mostrar_info(self):
    print(f"Título: {self.titulo}")
    print(f"Autor: {self.autor}")
    print(f"Páginas: {self.paginas}")
```

Este método permite mostrar los atributos del objeto.

Para utilizarlo:

```python
libro1.mostrar_info()
```

---

## Ejemplo de ejecución

Una posible ejecución del programa es:

```text
Información del libro:

Título: Ensayo sobre la ceguera
Autor: José Saramago
Páginas: 352

Información del libro:

Título: Ensayo sobre la lucidez
Autor: José Saramago
Páginas: 368

Información del libro:

Título: Cien años de soledad
Autor: Gabriel García Márquez
Páginas: 417
```

---

## Dificultades encontradas

Una de las principales dificultades fue comprender la diferencia entre una clase y un objeto.

También fue necesario comprender:

- El funcionamiento del constructor `__init__`.
- El uso de `self`.
- La relación entre atributos y objetos.
- La creación de diferentes objetos a partir de una misma clase.

---

## Cómo solucioné las dificultades

Para solucionar estas dificultades realicé diferentes pruebas creando varios objetos.

Al crear diferentes libros utilizando la misma clase pude observar que todos tienen los mismos atributos, pero cada objeto almacena información diferente.

Esto me ayudó a comprender que una clase funciona como una plantilla y que los objetos son instancias creadas a partir de ella.

---

## Aprendizajes

Con este ejercicio aprendí los conceptos básicos de Programación Orientada a Objetos.

Comprendí que:

- Una clase define la estructura de un objeto.
- Un objeto es una instancia de una clase.
- Los atributos almacenan información.
- Los métodos permiten realizar acciones.
- El constructor permite inicializar los objetos.
- `self` permite acceder a los atributos y métodos del objeto actual.

---

## Evidencia de ejecución

![Captura de consola](/Imagenes/Img_libros.png)
![Captura de consola](/Imagenes/img_libros2.png)

---

## Reflexión personal

Este ejercicio fue importante porque me permitió tener una primera aproximación a la Programación Orientada a Objetos.

Al principio me costaba diferenciar una clase de un objeto, pero después de crear varios libros utilizando la misma clase pude comprender mejor la diferencia.

También aprendí que utilizar clases permite organizar mejor la información y reutilizar código.

Considero que este ejercicio me dio una base importante para continuar aprendiendo Programación Orientada a Objetos en Python.

---

# 3. Sistema de Préstamos de Equipos

## Archivo

```text
Proyecto_integrador/sistema_prestamos_equipos.py
```

## Descripción

El Sistema de Préstamos de Equipos es el proyecto integrador desarrollado en Python.

El objetivo del programa es gestionar un inventario de equipos de cómputo dentro de una institución.

El sistema permite:

1. Visualizar los equipos registrados.
2. Ver si los equipos están disponibles o prestados.
3. Registrar nuevos préstamos.
4. Registrar devoluciones.
5. Consultar el historial de préstamos.
6. Agregar nuevos equipos.
7. Salir del programa.

Este proyecto integra los conceptos de listas, tuplas y diccionarios trabajados durante el curso.

---

## Objetivo

El objetivo principal del proyecto es aplicar diferentes estructuras de datos dentro de un programa funcional.

Los conceptos principales utilizados son:

- Listas.
- Tuplas.
- Diccionarios.
- Diccionarios anidados.
- Funciones.
- Condicionales.
- Ciclos.
- Entrada de datos.
- Menú interactivo.

También se busca practicar la organización del código mediante funciones independientes.

---

# Estructura principal de datos

El sistema utiliza un diccionario como estructura principal.

Un ejemplo de la estructura es:

```python
equipos = {
    "Portátil HP": {
        "disponible": True,
        "prestamos": []
    },
    "Portátil Lenovo": {
        "disponible": True,
        "prestamos": []
    },
    "Computador Dell": {
        "disponible": True,
        "prestamos": []
    }
}
```

El diccionario principal contiene todos los equipos.

Cada equipo contiene otro diccionario con dos elementos:

```text
disponible
prestamos
```

---

# Uso de diccionarios

Los diccionarios permiten organizar la información utilizando claves y valores.

Por ejemplo:

```python
equipos["Portátil HP"]["disponible"]
```

permite consultar si el equipo está disponible.

También se puede consultar su historial:

```python
equipos["Portátil HP"]["prestamos"]
```

La utilización de un diccionario anidado permite organizar toda la información relacionada con cada equipo.

---

# Uso de listas

Las listas se utilizan para guardar el historial de préstamos de cada equipo.

Cada equipo comienza con una lista vacía:

```python
"prestamos": []
```

Cuando se realiza un préstamo, se agrega un nuevo registro a esta lista.

Por ejemplo:

```python
[
    ("Sebastian", "10/08/2026")
]
```

Si se realizan más préstamos:

```python
[
    ("Sebastian", "10/08/2026"),
    ("Carlos", "15/08/2026")
]
```

La lista permite almacenar varios registros de préstamos.

---

# Uso de tuplas

Cada préstamo se guarda como una tupla.

La estructura utilizada es:

```python
(usuario, fecha)
```

Por ejemplo:

```python
("Sebastian", "10/08/2026")
```

La tupla contiene:

- Nombre del usuario.
- Fecha del préstamo.

Las tuplas son inmutables, lo que significa que sus elementos no se pueden modificar después de haber sido creadas.

Por esta razón son apropiadas para representar el registro de un préstamo.

---

# Función mostrar_equipos()

La función `mostrar_equipos()` permite mostrar todos los equipos y su estado actual.

Para recorrer el diccionario se utiliza:

```python
for nombre, datos in equipos.items():
```

El método `.items()` permite obtener tanto la clave como el valor de cada elemento del diccionario.

Un ejemplo de resultado es:

```text
--- EQUIPOS REGISTRADOS ---

- Portátil HP: Disponible
- Portátil Lenovo: Prestado
- Computador Dell: Disponible
```

Esta función permite conocer rápidamente qué equipos pueden ser prestados.

---

# Función registrar_prestamo()

La función `registrar_prestamo()` permite registrar un nuevo préstamo.

Primero muestra los equipos registrados.

Después solicita al usuario el nombre exacto del equipo.

```python
nombre_equipo = input("Ingrese el nombre exacto del equipo: ")
```

Después se valida que el equipo exista:

```python
if nombre_equipo not in equipos:
    print("El equipo no existe.")
    return
```

También se valida que esté disponible:

```python
if not equipos[nombre_equipo]["disponible"]:
    print("El equipo actualmente está prestado.")
    return
```

Después se solicita:

- Nombre del usuario.
- Fecha del préstamo.

Los datos se almacenan en una tupla:

```python
prestamo = (usuario, fecha)
```

Después se agrega la tupla a la lista:

```python
equipos[nombre_equipo]["prestamos"].append(prestamo)
```

Finalmente se cambia el estado del equipo:

```python
equipos[nombre_equipo]["disponible"] = False
```

De esta manera el equipo queda registrado como prestado.

---

# Función devolver_equipo()

La función `devolver_equipo()` permite registrar la devolución de un equipo.

Primero solicita el nombre exacto del equipo.

Después verifica que el equipo exista.

También comprueba que el equipo se encuentre actualmente prestado.

Cuando la devolución es válida se cambia el estado:

```python
equipos[nombre_equipo]["disponible"] = True
```

El historial de préstamos no se elimina.

Esto permite conservar los registros de los préstamos realizados anteriormente.

---

# Función ver_historial()

La función `ver_historial()` permite consultar todos los préstamos registrados.

Primero se recorren los equipos:

```python
for nombre, datos in equipos.items():
```

Después se obtiene la lista:

```python
prestamos = datos["prestamos"]
```

Si el equipo no tiene préstamos registrados:

```text
Sin préstamos registrados.
```

Si existen préstamos, se muestran los datos:

```text
Equipo: Portátil HP

- Usuario: Sebastian | Fecha: 10/08/2026
- Usuario: Carlos | Fecha: 15/08/2026
```

Esta función permite consultar el historial completo del sistema.

---

# Función agregar_equipo()

La función `agregar_equipo()` permite registrar nuevos equipos.

Primero se solicita el nombre:

```python
nombre_equipo = input("Ingrese el nombre del nuevo equipo: ")
```

Después se comprueba que el equipo no exista:

```python
if nombre_equipo in equipos:
    print("El equipo ya existe en el sistema.")
    return
```

Si el equipo es nuevo, se agrega al diccionario:

```python
equipos[nombre_equipo] = {
    "disponible": True,
    "prestamos": []
}
```

El nuevo equipo queda:

- Disponible.
- Sin préstamos registrados.

---

# Función menu()

La función `menu()` controla el funcionamiento principal del programa.

Se utiliza un ciclo `while`:

```python
while True:
```

Esto permite que el menú se muestre continuamente hasta que el usuario decida salir.

Las opciones son:

```text
1. Ver equipos disponibles
2. Registrar préstamo
3. Devolver equipo
4. Ver historial de préstamos
5. Agregar nuevo equipo
6. Salir
```

Dependiendo de la opción seleccionada se llama a la función correspondiente.

Por ejemplo:

```python
if opcion == "1":
    mostrar_equipos()

elif opcion == "2":
    registrar_prestamo()

elif opcion == "3":
    devolver_equipo()
```

Cuando el usuario selecciona salir se utiliza:

```python
break
```

El `break` permite terminar el ciclo `while` y finalizar el programa.

---

# Validaciones del sistema

El programa realiza diferentes validaciones para evitar errores.

## Equipo inexistente

Si el usuario escribe un equipo que no existe:

```text
El equipo no existe.
```

## Equipo prestado

Si intenta prestar un equipo que ya está ocupado:

```text
El equipo actualmente está prestado.
```

## Equipo repetido

Si intenta agregar un equipo que ya está registrado:

```text
El equipo ya existe en el sistema.
```

## Devolución

El programa verifica que el equipo exista y que esté prestado antes de marcarlo como disponible.

Estas validaciones permiten que el programa sea más seguro y evitan modificar información incorrectamente.

---

# Ejemplo de ejecución

## Menú principal

```text
==============================
   SISTEMA DE PRÉSTAMOS
==============================

1. Ver equipos disponibles
2. Registrar préstamo
3. Devolver equipo
4. Ver historial de préstamos
5. Agregar nuevo equipo
6. Salir

Seleccione una opción:
```

---

## Ver equipos

```text
Seleccione una opción: 1

--- EQUIPOS REGISTRADOS ---

- Portátil HP: Disponible
- Portátil Lenovo: Disponible
- Computador Dell: Disponible
```

---

## Registrar préstamo

```text
Seleccione una opción: 2

--- REGISTRAR PRÉSTAMO ---

Ingrese el nombre exacto del equipo: Portátil HP
Ingrese el nombre del usuario: Sebastian
Ingrese la fecha del préstamo: 10/08/2026

Préstamo registrado correctamente.
```

Después de realizar el préstamo:

```text
- Portátil HP: Prestado
```

---

## Devolver equipo

```text
Seleccione una opción: 3

Ingrese el nombre exacto del equipo: Portátil HP

Equipo devuelto correctamente.
```

Después de la devolución:

```text
- Portátil HP: Disponible
```

---

## Consultar historial

```text
Seleccione una opción: 4

--- HISTORIAL DE PRÉSTAMOS ---

Equipo: Portátil HP
- Usuario: Sebastian | Fecha: 10/08/2026

Equipo: Portátil Lenovo
Sin préstamos registrados.

Equipo: Computador Dell
Sin préstamos registrados.
```

---

## Agregar equipo

```text
Seleccione una opción: 5

Ingrese el nombre del nuevo equipo: MacBook Air

Equipo agregado correctamente.
```

El nuevo equipo queda registrado como disponible.

---

# Integración de listas, tuplas y diccionarios

Uno de los objetivos principales del proyecto era utilizar las tres estructuras de datos dentro de una misma aplicación.

La estructura se puede representar de la siguiente manera:

```text
Diccionario principal
│
├── Equipo
│   │
│   ├── disponible
│   │
│   └── prestamos
│       │
│       └── Lista
│           │
│           ├── Tupla
│           │   ├── Usuario
│           │   └── Fecha
│           │
│           └── Tupla
│               ├── Usuario
│               └── Fecha
│
└── Otro equipo
```

En resumen:

### Diccionarios

Se utilizan para almacenar los equipos y organizar su información.

### Listas

Se utilizan para almacenar el historial de préstamos.

### Tuplas

Se utilizan para guardar los datos de cada préstamo.

---

# Dificultades encontradas

La principal dificultad fue trabajar con diccionarios anidados.

Por ejemplo:

```python
equipos[nombre_equipo]["disponible"]
```

Al principio era difícil entender que primero se debía acceder al equipo y después al dato que estaba dentro de ese equipo.

También tuve dificultad para comprender cómo almacenar tuplas dentro de una lista.

Otra dificultad fue organizar todas las operaciones mediante funciones.

---

# Cómo solucioné las dificultades

Para solucionar estas dificultades realicé diferentes pruebas con los datos.

Primero practiqué cómo acceder a los equipos dentro del diccionario.

Después comprendí cómo acceder a los datos almacenados dentro de cada equipo.

También practiqué el uso de `append()` para agregar nuevos préstamos a las listas.

Finalmente organicé cada operación en una función diferente.

Esto hizo que el programa fuera más organizado y fácil de entender.

---

# Conceptos aprendidos

Durante el desarrollo del proyecto aprendí:

| Concepto | Aplicación |
|---|---|
| Lista | Almacenar el historial de préstamos |
| Tupla | Guardar usuario y fecha |
| Diccionario | Almacenar los equipos |
| Diccionario anidado | Organizar información de cada equipo |
| Funciones | Separar las diferentes operaciones |
| `if` | Realizar validaciones |
| `for` | Recorrer los equipos |
| `while` | Mantener funcionando el menú |
| `input()` | Recibir información del usuario |
| `print()` | Mostrar información |
| `return` | Finalizar una función |
| `break` | Salir del ciclo |

---

# Evidencias de ejecución

## Menú principal

![Menu principal](/Imagenes/menu_pricipal.png)

## Equipos registrados

![Lista y estado](/Imagenes/lista%20equipos.png)

## Registro de préstamo

![Registro prestamo](/Imagenes/proceso%20prestamo.png)

## Devolución
![Devolucion prestamo](/Imagenes/devolucion.png)
## Historial de préstamos

![Historial prestamo](/Imagenes/proceso%20prestamo.png)

## Agregar equipo

![Proceso equipo nuevo](/Imagenes/registro%20equipo%20nuevo.png)

---

# Reflexión personal

Este proyecto me permitió aplicar varios conceptos de Python dentro de un mismo programa.

Uno de los aprendizajes más importantes fue comprender cuándo utilizar listas, tuplas y diccionarios.

Las listas fueron utilizadas para almacenar varios préstamos, las tuplas para guardar el usuario y la fecha de cada préstamo y los diccionarios para organizar la información de los equipos.

También aprendí que dividir el programa en funciones permite organizar mejor el código.

Cada función tiene una responsabilidad específica, por ejemplo, una función se encarga de registrar préstamos, otra de realizar devoluciones y otra de consultar el historial.

La parte que más dificultad me presentó fue trabajar con diccionarios anidados, pero después de practicar pude comprender mejor cómo acceder a cada nivel de información.

Considero que este proyecto me ayudó a mejorar mi lógica de programación y a comprender cómo diferentes conceptos pueden combinarse para crear un programa funcional.

---

# Conclusiones generales

La realización de estas tres actividades me permitió practicar diferentes conceptos de Python de una manera progresiva.

Con el ejercicio de **Cuenta Bancaria y Encapsulación** aprendí cómo proteger y controlar los atributos de una clase mediante propiedades y setter.

Con el ejercicio de **Gestión de Biblioteca** comprendí mejor los conceptos básicos de Programación Orientada a Objetos, como clases, objetos, atributos, métodos y constructores.

Finalmente, con el **Sistema de Préstamos de Equipos** pude integrar listas, tuplas, diccionarios, funciones, condicionales y ciclos dentro de un programa completo.

Cada ejercicio presentó diferentes dificultades, pero mediante la práctica y las pruebas pude comprender mejor los conceptos.

Considero que estas actividades me ayudaron a mejorar mi lógica de programación y me dieron una base para continuar aprendiendo Python y Programación Orientada a Objetos.

---

# Resumen de las actividades

| Actividad | Archivo | Principales conceptos |
|---|---|---|
| Cuenta Bancaria y Encapsulación | `encapsulacion_cuenta_bancaria.py` | Clases, objetos, encapsulación, propiedades y setter |
| Gestión de Biblioteca | `gestion_biblioteca.py` | Clases, objetos, atributos, métodos y constructores |
| Sistema de Préstamos de Equipos | `sistema_prestamos_equipos.py` | Listas, tuplas, diccionarios, funciones y menú |

---

# Estructura final

```text
FUNDAMENTOS DE PYTHON
│
├── Proyecto_integrador
│   └── sistema_prestamos_equipos.py
│
├── Taller_Clases_POO_Biblioteca
│   ├── encapsulacion_cuenta_bancaria.py
│   └── gestion_biblioteca.py
│
└── README.md
```

---

# Autor

**Nombre:** Sebastian Torres

**Lenguaje utilizado:** Python

**Actividad:** Fundamentos de Python

**Temas trabajados:**

- Programación Orientada a Objetos.
- Clases y objetos.
- Encapsulación.
- Propiedades.
- Listas.
- Tuplas.
- Diccionarios.
- Funciones.
- Condicionales.
- Ciclos.

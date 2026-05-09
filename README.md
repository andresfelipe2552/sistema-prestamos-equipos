# Proyecto de clase - Sistema de Préstamos de Equipos

## Descripción General del Proyecto

El objetivo de este proyecto es desarrollar una aplicación en Python llamada **“Sistema de Préstamos de Equipos”** que permita gestionar el inventario, los préstamos y las devoluciones de equipos de cómputo dentro de una institución.

Este proyecto busca aplicar de manera integrada los conceptos de listas, tuplas y diccionarios mediante la construcción de una solución funcional y modular.

---

## Contexto

En muchas instituciones educativas o empresariales, es necesario llevar un control organizado del inventario de equipos y los préstamos que realizan los usuarios.

Este proyecto simula un sistema sencillo que permite:

- Visualizar qué equipos están disponibles o prestados.
- Registrar nuevos préstamos y asociarlos a un usuario.
- Marcar devoluciones y actualizar el estado de los equipos.
- Guardar un historial de préstamos por cada equipo.

---

## Objetivos de Aprendizaje

### Comprender y aplicar listas
Utilizar listas para almacenar de forma ordenada el historial de préstamos de cada equipo.

### Trabajar con tuplas
Registrar los datos de cada préstamo mediante tuplas inmutables con el formato:

```python
(usuario, fecha)
```

### Gestionar datos con diccionarios
Usar un diccionario anidado como estructura principal para almacenar equipos, disponibilidad y préstamos.

### Desarrollar funciones modulares
Organizar el programa en funciones reutilizables y fáciles de mantener.

### Implementar un menú interactivo
Facilitar la navegación entre las diferentes operaciones del sistema.

---

## Enfoque del Proyecto

| Concepto | Aplicación |
| --- | --- |
| Listas | Historial de préstamos |
| Tuplas | Datos de cada préstamo |
| Diccionarios | Gestión de equipos y estados |

---

# Instrucciones paso a paso

Crear un archivo llamado:

```python
prestamos_equipos.py
```

---

## 1. Función `mostrar_equipos()`

Debe mostrar todos los equipos registrados y su estado actual.

### Requisitos
- Recorrer el diccionario de equipos.
- Mostrar nombre y disponibilidad.

---

## 2. Función `registrar_prestamo()`

Debe permitir registrar préstamos de equipos.

### Requisitos
- Mostrar equipos disponibles.
- Solicitar el nombre exacto del equipo.
- Validar existencia y disponibilidad.
- Solicitar nombre del usuario.
- Guardar una tupla `(usuario, fecha)`.
- Cambiar el estado del equipo a no disponible.

---

## 3. Función `devolver_equipo()`

Debe marcar un equipo como devuelto.

### Requisitos
- Solicitar nombre del equipo.
- Validar existencia.
- Validar que esté prestado.
- Cambiar estado a disponible.

---

## 4. Función `ver_historial()`

Debe mostrar el historial completo de préstamos.

### Requisitos
- Recorrer todos los equipos.
- Mostrar usuarios y fechas.
- Indicar cuando no existan préstamos.

---

## 5. Función `agregar_equipo()`

Debe permitir registrar nuevos equipos.

### Requisitos
- Solicitar nombre del nuevo equipo.
- Verificar que no exista.
- Agregar:
  - `disponible = True`
  - Lista vacía de préstamos.

---

## 6. Función `menu()`

Debe implementar un menú interactivo con las siguientes opciones:

1. Ver equipos disponibles
2. Registrar préstamo
3. Devolver equipo
4. Ver historial de préstamos
5. Agregar nuevo equipo
6. Salir

### Requisitos
- Validar opciones.
- Llamar funciones correspondientes.
- Repetirse hasta seleccionar salir.

---

## Comentarios y claridad

El código debe:

- Tener comentarios explicativos.
- Mostrar mensajes claros para el usuario.
- Informar errores y confirmaciones.
- Mantener una experiencia intuitiva.

---

## Resultado Esperado

Al finalizar el proyecto se tendrá un sistema funcional que permitirá:

- Gestionar préstamos de equipos.
- Consultar disponibilidad.
- Registrar devoluciones.
- Ver historial de préstamos.
- Agregar nuevos equipos al inventario.
- Navegar mediante un menú interactivo.

---

## Conclusión

Con el desarrollo de este proyecto se logró aplicar de manera práctica los conceptos fundamentales de Python relacionados con listas, tuplas y diccionarios. Además, se fortaleció la lógica de programación mediante la creación de funciones modulares y un menú interactivo que facilita la navegación del sistema.

El proyecto permitió comprender cómo organizar información de forma estructurada para gestionar préstamos, devoluciones e historial de equipos dentro de una institución. También se aprendió la importancia de validar datos y mantener un flujo claro para el usuario.

Finalmente, este sistema demuestra cómo los conceptos básicos de programación pueden integrarse para construir aplicaciones funcionales, organizadas y fáciles de ampliar en futuros proyectos.

![Imagen 1](img/prestamos_equipos.png)

![Imagen 2](img/prestamos_equipos2.png)

![Imagen 3](img/prestamos_equipos3.png)
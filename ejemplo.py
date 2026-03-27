"""
Ejemplo de calculadora con funciones básicas.

Este archivo contiene un pequeño script en Python que implementa tres operaciones aritméticas
(añadir, restar y multiplicar) y las demuestra en la función ``main``.

El objetivo principal es servir como ejemplo didáctico de cómo estructurar un
programa con funciones, documentación y ejecución condicional.
"""

# ---------------------------------------------------------------------------
# Función de suma
# ---------------------------------------------------------------------------
# La función ``suma`` toma dos argumentos, ``a`` y ``b``, y devuelve su suma.
# Se incluye una docstring que explica brevemente la finalidad de la función.
# La docstring es útil para herramientas de ayuda interactiva y para lectores.
# ---------------------------------------------------------------------------

def suma(a, b):
    """Devuelve la suma de a y b.

    Parameters
    ----------
    a : int or float
        El primer operando.
    b : int or float
        El segundo operando.

    Returns
    -------
    int or float
        La suma de ``a`` y ``b``.

    Examples
    --------
    >>> suma(2, 3)
    5
    """
    return a + b

# ---------------------------------------------------------------------------
# Función de resta
# ---------------------------------------------------------------------------
# La función ``resta`` calcula la diferencia entre ``a`` y ``b``.
# Se mantiene la misma estructura de documentación para coherencia.
# ---------------------------------------------------------------------------

def resta(a, b):
    """Devuelve la resta de a y b.

    Parameters
    ----------
    a : int or float
        El minuendo.
    b : int or float
        El sustraendo.

    Returns
    -------
    int or float
        El resultado de ``a - b``.

    Examples
    --------
    >>> resta(5, 3)
    2
    """
    return a - b

# ---------------------------------------------------------------------------
# Función de multiplicación
# ---------------------------------------------------------------------------
# La función ``multiplicacion`` devuelve el producto de dos números.
# Se sigue el mismo patrón de docstring para consistencia.
# ---------------------------------------------------------------------------

def multiplicacion(a, b):
    """Devuelve la multiplicación de a y b.

    Parameters
    ----------
    a : int or float
        El primer factor.
    b : int or float
        El segundo factor.

    Returns
    -------
    int or float
        El producto ``a * b``.

    Examples
    --------
    >>> multiplicacion(4, 5)
    20
    """
    return a * b

# ---------------------------------------------------------------------------
# Función principal ``main``
# ---------------------------------------------------------------------------
# Esta función actúa como punto de entrada del programa cuando se ejecuta el
# archivo directamente (no importado).  En el contexto de este ejemplo,
# simplemente demuestra el uso de las funciones anteriores.
# ---------------------------------------------------------------------------

def main():
    # Mensaje de bienvenida
    print("Hola Mundo")

    # Variables de ejemplo para las operaciones
    x, y = 5, 3

    # Mostrar los resultados de cada operación utilizando f-strings
    print(f"{x} + {y} = {suma(x, y)}")
    print(f"{x} - {y} = {resta(x, y)}")
    print(f"{x} * {y} = {multiplicacion(x, y)}")

# ---------------------------------------------------------------------------
# Condicional de ejecución
# ---------------------------------------------------------------------------
# Si el script se ejecuta directamente (no se importa como módulo), el
# bloque ``if __name__ == "__main__":`` asegura que la función ``main``
# se invoque.  Esto permite reutilizar el módulo sin ejecutar el código
# de demostración.
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    main()

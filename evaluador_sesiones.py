def validar_sesion(duracion: int, clics: int) -> bool:
    """Verifica que la duración y los clics no sean valores negativos."""
    return duracion >= 0 and clics >= 0


def clasificar_compromiso(duracion: int, clics: int) -> str:
    """
    Calcula el nivel de compromiso de una sesión:
    - 'Alto': duración > 180 s y clics > 8
    - 'Bajo': duración < 60 s o clics < 3
    - 'Medio': en cualquier otro caso
    """
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


def mostrar_informe(sesiones: list) -> None:
    """Recorre la matriz de sesiones y muestra el ID del cliente y su clasificación."""
    print("=" * 68)
    print("INFORME DE COMPROMISO DE SESIONES EN PLATAFORMA")
    print("=" * 68)

    for fila in sesiones:
        id_cliente, duracion, clics = fila

        if not validar_sesion(duracion, clics):
            print(f"ID Cliente: {id_cliente:<10} | Estado: Datos inválidos")
            continue

        clasificacion = clasificar_compromiso(duracion, clics)
        print(
            f"ID Cliente: {id_cliente:<10} | Duración: {duracion:>3}s | "
            f"Clics: {clics:>2} | Compromiso: {clasificacion}"
        )

    print("=" * 68)


def main() -> None:
    # Matriz con 6 sesiones (cumple el mínimo de 5): [ID_Cliente, Duracion_Segundos, Clics]
    matriz_sesiones = [
        ["CLI-101", 215, 11],  # Alto (>180s y >8 clics)
        ["CLI-102", 40, 6],    # Bajo (duración < 60s)
        ["CLI-103", 135, 5],   # Medio (caso intermedio)
        ["CLI-104", 250, 2],   # Bajo (clics < 3)
        ["CLI-105", 185, 9],   # Alto (>180s y >8 clics)
        ["CLI-106", 75, 4],    # Medio (caso intermedio)
    ]
    mostrar_informe(matriz_sesiones)


if __name__ == "__main__":
    main()

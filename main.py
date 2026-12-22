
import numpy as np
import matplotlib.pyplot as plt

# ==========================================
# 1. SOLUCION EXACTA
# Ecuacion diferencial: dy/dt = t*y
# Condicion inicial: y(0) = 1
# ==========================================

def solucion_exacta(t):
    return np.exp(t**2 / 2)


# ==========================================
# 2. METODO DE EULER
# ==========================================

def metodo_euler(f, t0, y0, h, tf):

    n = int((tf - t0) / h)

    t = np.linspace(t0, tf, n + 1)
    y = np.zeros(n + 1)

    y[0] = y0

    for i in range(n):
        y[i + 1] = y[i] + h * f(t[i], y[i])

    return t, y


# ==========================================
# 3. DEFINIR EL PROBLEMA
# ==========================================

def main():

    # Funcion de la ecuacion diferencial
    f = lambda t, y: t * y

    # Condicion inicial
    t0 = 0
    y0 = 1

    # Intervalo y paso
    tf = 1
    h = 0.2

    # Aplicar metodo de Euler
    t, y_euler = metodo_euler(f, t0, y0, h, tf)

    # Calcular solucion exacta
    y_exacta = solucion_exacta(t)

    # Calcular error absoluto
    error = np.abs(y_exacta - y_euler)

    # ======================================
    # 4. MOSTRAR RESULTADOS
    # ======================================

    print("ECUACION DIFERENCIAL: dy/dt = t*y")
    print("Condicion inicial: y(0) = 1")
    print("Intervalo: [0,1]")
    print("Paso: h = 0.2\n")

    print("    t       Euler       Exacta       Error")
    print("---------------------------------------------")

    for i in range(len(t)):
        print(
            f"{t[i]:.1f}    "
            f"{y_euler[i]:.6f}    "
            f"{y_exacta[i]:.6f}    "
            f"{error[i]:.6f}"
        )

    print("\nError final:", error[-1])

    # ======================================
    # 5. GRAFICAR RESULTADOS
    # ======================================

    t_suave = np.linspace(0, 1, 100)

    plt.plot(
        t_suave,
        solucion_exacta(t_suave),
        label="Solucion exacta"
    )

    plt.plot(
        t,
        y_euler,
        "o--",
        label="Metodo de Euler"
    )

    plt.xlabel("Tiempo (t)")
    plt.ylabel("y(t)")
    plt.title("Comparacion: Solucion exacta vs Euler")

    plt.legend()
    plt.grid()

    plt.savefig("comparacion_soluciones.png")
    plt.show()


if __name__ == "__main__":
    main()

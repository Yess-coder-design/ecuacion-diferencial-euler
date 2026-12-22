
# Ecuación diferencial separable y método de Euler

## 1. Descripción del problema

En este proyecto se resuelve una ecuación diferencial ordinaria
mediante dos procedimientos:

- Método analítico de separación de variables.
- Método numérico de Euler.

La ecuación diferencial seleccionada es:

dy/dt = t*y

Con la condición inicial:

y(0) = 1

Se trabajará en el intervalo [0,1], utilizando un paso h = 0.2.

## 2. Solución analítica

Partimos de la ecuación:

dy/dt = t*y

Separamos las variables:

dy/y = t dt

Integramos ambos lados:

∫(1/y)dy = ∫t dt

Obtenemos:

ln|y| = t²/2 + C

Despejamos y:

y = C*e^(t²/2)

Aplicamos la condición inicial y(0) = 1:

1 = C*e^0

Por lo tanto:

C = 1

La solución exacta es:

y(t) = e^(t²/2)

## 3. Método de Euler

Para aproximar la solución utilizamos la fórmula:

y(n+1) = y(n) + h*f(t(n),y(n))

En nuestro problema:

f(t,y) = t*y

Y el paso utilizado es:

h = 0.2

Por lo tanto, la fórmula aplicada es:

y(n+1) = y(n) + 0.2*t(n)*y(n)

El método comienza con la condición inicial:

t(0) = 0
y(0) = 1

Y calcula las aproximaciones hasta llegar a t = 1.

## 4. Comparación de resultados

El programa calcula:

- La solución aproximada mediante Euler.
- La solución exacta.
- El error absoluto entre ambas soluciones.

El error absoluto se calcula mediante:

Error = |Solución exacta - Solución aproximada|

También se genera una gráfica para comparar
visualmente los dos resultados.

## 5. Herramientas utilizadas

- Python
- NumPy
- Matplotlib
- Visual Studio Code
- Git y GitHub

## 6. Ejecución del programa

Primero instalar las dependencias:

python3 -m pip install -r requirements.txt

Después ejecutar:

python3 main.py

## 7. Conclusión

El método de separación de variables permite
obtener una solución exacta de la ecuación diferencial.

Por otra parte, el método de Euler permite
aproximar numéricamente su comportamiento.

Al comparar ambos resultados se observa que
Euler presenta un error de aproximación, debido
al tamaño del paso utilizado.

En este ejercicio se utiliza h = 0.2 para
observar la diferencia entre ambos métodos.

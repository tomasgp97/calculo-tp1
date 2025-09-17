import math
import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import interp1d, CubicSpline

def newton_raphson(f, deriv, x0, cota, max_iterations=100):
    #xn es mi actual, x_next el siguiente
    xn = x0 
    
    for i in range(0, max_iterations): 
        print('|----------------------------------------------------------------------------|')
        print(f'starting interation: {i}')
        print(f'current iteration value: {xn}')
        
        fxn = f(xn)    
        derivxn = deriv(xn)  
        x_next = xn - (fxn/derivxn) 
        
        diff = abs(x_next-xn)
        print(f'difference value between iterations: {diff}')

        if diff < cota:         
            print('|----------------------------------------------------------------------------|')
            print(f'iterations: {i}')
            print(f'diference: {diff}')
            print(f'diff with division {diff/xn}')
            print('|----------------------------------------------------------------------------|')

            return x_next
        
        xn = x_next
    
    #si no la encuntro en mis max iterations
    print(f'iterations: {max_iterations}') 
    print(f'difference: {diff}')            
    return xn

def raices():
    
    x1a = lambda f: 1 - (math.sqrt(1- math.pi/f))
    x1b =  lambda f:  (math.pi/f)/(1+math.sqrt(1-(math.pi/f)))
    
    i = 10
    while(i < 1000000000000000000000000000000000):
        print('|----------------------------------------------------------------------------|')
        print(f'  x1a({i}) is {x1a(i)}')
        print('|............................................................................|')
        print(f'  x1b({i}) is {x1b(i)}')
        print('|............................................................................|')

        dif = x1a(i)-x1b(i)
        print(f'  difference between expressions {i} is: {dif}')

        if(x1a(i) == 0 or x1b(i) == 0):
            print(f'  value that causes difference: {i} with diff: {dif}.')
            # fval = i
            # print(f'el valor de la funcion original evaluada en x1a({i}) es: {ec(x1a(i))}.')
            break
        i = i*10

    return i #f


def main():
    fval = raices()
    equation_with_f = lambda x: x**2 - 2*x + (math.pi/fval)
    deriv = lambda x: 2*x - 2
    
    newton_output1 = newton_raphson(equation_with_f, deriv, 10, 1e-6, 100)
    print('|----------------------------------------------------------------------------|')
    newton_output2 = newton_raphson(equation_with_f, deriv, -10, 1e-6, 100)

if __name__ == "__main__":
    main()

    



































    #region
def biseccion(f, a, b, cota, max_iter):
    """
    Método de bisección para encontrar la raíz de una función f(x) = 0.
    
    Parámetros:
    f: La función de la cual se busca la raíz.
    a: Extremo inferior del intervalo.
    b: Extremo superior del intervalo.
    cota: Cota de error deseada para la aproximación de la raíz.
    max_iter: Número máximo de iteraciones.
    
    Retorna:
    La raíz aproximada de la función dentro del intervalo [a, b].
    """
    i = 0
    error = cota + 1  # Se inicializa el error con un valor mayor a la cota [6]
    p_ant = a         # Guarda el valor anterior de 'p' para el cálculo del error [6]
    
    while error > cota and i <= max_iter:
        p = (a + b) / 2.0  # Calcula el punto medio [4, 7]
        error = abs(p - p_ant) # Calcula el error entre la aproximación actual y la anterior [7]
        p_ant = p              # Actualiza el valor anterior de 'p' [7]
        i += 1                 # Incrementa el contador de iteraciones [7]
        
        fa = f(a)
        fp = f(p)
        
        if fa * fp > 0:    # Si f(a) y f(p) tienen el mismo signo, la raíz está en [p, b] [7]
            a = p
        elif fa * fp < 0:  # Si f(a) y f(p) tienen signos opuestos, la raíz está en [a, p] [7]
            b = p
        else:              # Si f(p) es cero, 'p' es la raíz exacta [7]
            print(f"# iteraciones: {i}")
            return p
            
    print(f"# iteraciones: {i}")    [7]
    print(f"Error: {error}")        [7]
    return p
#endregion
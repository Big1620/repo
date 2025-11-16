#Ejercicio 14

#Enunciado: Diseña un programa que muestre los primeros n términos de la serie de Fibonacci, donde n es un entero positivo ingresado por el usuario.

#Objetivo: Manejo de ciclos y variables acumuladoras para generar secuencias recursivas iterativas.

def pedir_digito():

    while True: 
        try: 
            n = int(input("Por favor ingrese el número de digitos que quiere observar (solo positiivos)"))

            if n <= 0:
                print("Ingrese un número mayor a cero")
                
            return n 
        except ValueError:
            print("Entrada Invalida. Ingrese un entero")


def generar_fibonacci(n: int)-> int:

    numero = 1
    numeroant = 0
    for i in range(n):
        print(numero)
        vtemp = numero
        numero = numeroant + numero
        numeroant = vtemp




def main():
    contador = pedir_digito()
    print("\nSerie de Fibonacci:")
    generar_fibonacci(contador)



if __name__ == "__main__":
    main()


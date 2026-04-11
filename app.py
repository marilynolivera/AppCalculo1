def suma(x,y):
    return x+y
# Todo lo que esté debajo de este 'if' SOLO se ejecuta si corres 
# el archivo manualmente en tu PC, pero NO cuando corres los tests.
if __name__ == "__main__":
    print("Ingresa dos numeros para sumar: ")
    x = int(input("Primer numero: "))
    y = int(input("Segundo numero: "))
    print(suma(x, y))

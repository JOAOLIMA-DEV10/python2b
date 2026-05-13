try:
    n1 = int(input("digite o primeiro numero: "))
    n2 = int(input("digite o segundo numero"))
    soma = n1+n2
    print(soma)
except ValueError:
    print("digite um valor válido")

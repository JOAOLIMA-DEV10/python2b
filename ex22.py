try:
    valor= float(input("Digite o valor"))
    qtd= int(input("Digite a quantidade"))
    venda = qtd * valor
    print(venda)
except:
    print("Digite um valor válido")

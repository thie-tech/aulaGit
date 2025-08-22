valorcompra=float(input('digite o valor da compra do cliete: '))

if valorcompra >= 100:
    desconto=float(valorcompra - (valorcompra/10))
    print('valor da compra com desconto é: ', desconto)
else:
    print('valor da compra sem desconto: ', valorcompra)
    
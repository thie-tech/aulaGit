febre=input("voce esta com febre? (s/n)")

if febre == "s":
    dor_de_cabeça = input ("voce esta com dor de cabeça (s/n)")
    if dor_de_cabeça  == "s":
        print("possivel diagnóstico: Gripe!")
    else:
        print("possivel diagnóstico: infecção leve.")
else:
    coriza=input ("voce esta com coriza? (s/n)")
    if coriza == "s":
        print("possivel resfriado comum.")
    else:
        print("possivel diagnóstico: estado normal ou outra condição")
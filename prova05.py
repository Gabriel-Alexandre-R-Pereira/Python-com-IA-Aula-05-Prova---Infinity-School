def maior_numero(*nums):
    maior_num = nums[0]
   
    for num in nums:
        if num > maior_num:
            maior_num = num
   
    return maior_num

lista_numeros = []
for numero in range(3):
    numero = float(input("Digite um número: "))
    lista_numeros.append(numero)

print(f"Na lista {lista_numeros} o maior número é: {maior_numero(*lista_numeros)}")
soma = 0
quantidade = 0

while True:
    num = float(input("Digite um número (ou -1 para encerrar): "))
    
    if num == -1:
        break
    
    soma += num
    quantidade += 1

if quantidade > 0:
    media = soma / quantidade
    print(f"A média dos números digitados é: {media:.2f}")
else:
    print("Nenhum número válido foi digitado.")
    
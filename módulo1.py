#atividade 07
registro = input("Digite seu nome: ")

filme = input("Digite o seu filme: ")

quantidade = int(input("Quantidade de ingressos: "))

preco_ingresso = 35.00

total = quantidade * preco_ingresso

print ("Valor do total da compra: ", total)

pagamento = input("Forma de pagamento (Cartão deb/Cartão cred/PIX): ")
opcao = input("Escolha a opção (1, 2 ou 3): ")
if opcao == "1":
    print("Você escolheu PIX. Gerando QR Code...")
elif opcao == "2":
    print("Você escolheu Cartão de Crédito. Insira o cartão na máquina.")
elif opcao == "3":
    print("Você escolheu Cartão de Débito. Insira o cartão na máquina.")
else:
    print("Opção inválida! Por favor, escolha 1, 2 ou 3.")

senha_correta = "renanbla09"
tentativa = ""

while tentativa != senha_correta:
    tentativa = input("Digite sua senha : ")
    
    if tentativa != senha_correta:
        print("Senha incorreta! Tente novamente.")
    else:
        print("cocluido!")

print("Compra finalizada com sucesso! Aproveite seu filme, ", registro)




 




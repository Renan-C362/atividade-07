
precos = {1: 40.00, 2: 20.00, 3: 15.00}

print("--- ESCOLHA O TIPO DE INGRESSO ---")
print("1 - Inteira (R$ 40,00)")
print("2 - Meia-entrada (R$ 20,00)")
print("3 - Infantil (R$ 15,00)")
 
 
 


print("1 - Cartão de Crédito / 2 - PIX / 3 - Dinheiro")
pagamento = input("Escolha a forma de pagamento: ")

print(f"Compra confirmada!")
print(f"Cliente: {nome}")
print(f"Filme: {filme_escolhido}")
print(f"Total: {quantidade} ingresso(s) - R$ {valor_total:.2f}")
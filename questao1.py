# Apresentar boas vindas
print('*Seja bem-vindo a loja de games do Higor Rocha*')

# perguntar o valor do pedido e qtd de parcelas
vlr_pedido = float(input('\n Digite o valor do pedido: '))
qtd_parc = int(input('\n Digite a quatidade de parcelas: '))

# Implementar os juros
if (qtd_parc < 4):
    juros = 0
# Calcular o valor da parcela
    parc = vlr_pedido * (1 + juros) / qtd_parc 

elif (qtd_parc >= 4 and qtd_parc < 6):
    juros = 4 / 100
# Calcular o valor da parcela
    parc = vlr_pedido * (1 + juros) / qtd_parc

elif (qtd_parc >= 6 and qtd_parc < 9):
    juros = 8 / 100
# Calcular o valor da parcela
    parc = vlr_pedido * (1 + juros) / qtd_parc 

elif (qtd_parc >= 9 and qtd_parc < 13):
    juros = 16 / 100
# Calcular o valor da parcela
    parc = vlr_pedido * (1 + juros) / qtd_parc 

else:
    (qtd_parc >= 13)
    juros = 32 / 100
# Calcular o valor da parcela
    parc = vlr_pedido * (1 + juros) / qtd_parc 
# Implementar o valor total parcelado
vlr_parc = parc * qtd_parc

print(f'\n O valor da parcela é: R$ {parc: .2f}') 
print(f'\n O valor total parcelado é: R$ {vlr_parc: .2f}')
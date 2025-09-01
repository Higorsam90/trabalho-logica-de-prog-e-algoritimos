print('*Seja bem-vindo ao restaurante do Higor Rocha*\n')
print(' '* 17,'# CARDÁPIO #')
print('|','Tamanho','|','Bife Acebolado(BA)','|','Filé de Frango(FF)','|')
print('-' * 53)
print('|',' ' * 2,'P',' ' * 2,'|',' '* 4,'R$ 16,00',' '* 4, '|',' '* 4,'R$ 15,00',' '* 4,'|')
print('|',' ' * 2,'M',' ' * 2,'|',' '* 4,'R$ 18,00',' '* 4, '|',' '* 4,'R$ 17,00',' '* 4,'|')
print('|',' ' * 2,'G',' ' * 2,'|',' '* 4,'R$ 22,00',' '* 4, '|',' '* 4,'R$ 21,00',' '* 4,'|')

total = 0

while True:
    sabor = input('Digite qual sabor desejado BA/BF: ')
    if sabor != 'BA':
        print('Sabor inválido! Tente novamente')
        continue
    
    tam = input('Digite qual tamanho desejado P/M/G: ')
    if (tam != 'P' and sabor != 'M' and sabor != 'G'):
        print('Tamanho inválido! Tente novamente')
    
    elif tam == 'P' and sabor == 'BA':
        valor = total + 16.00
    elif tam == 'M' and sabor == 'BA':
        valor = total + 18.00
    elif tam == 'G' and sabor == 'BA':
        valor = total + 22.00
    
    elif tam == 'P' and sabor == 'FF':
        valor = total + 15.00
    elif tam == 'M' and sabor == 'FF':
        valor = total + 17.00
    elif tam == 'G' and sabor == 'FF':
        valor = total + 21.00
    
    print(f'Seu pedido foi Bife Acebolado no Tamanho {tam}: R$ {valor}')







# Perguntar o tamanho e dar tamanho inválido
# Implementar combinações de sabor e tamanho
# Somar os respectivos valores
# Fazer um laço de repeticão se quiser algo mais
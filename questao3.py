print('*Seja bem-vindo a loja de camisetas do Higor Rocha*\n')

# Função que pergunta o modelo de camisetas
def escolha_modelo():
    while True:
        print('MCS = Manga Curta Simples')
        print('MLS = Manga Longa Simples')
        print('MCE = Manga Curta com Estampa')
        print('MLE = Manga Longa com Estampa')
        print('Entre com o modelo desejado:')

        #transforma o que o usuário digitar em maiúscula
        modelo = input('>> ').upper() 

        # Opcões de entrada do usuário
        if modelo == 'MCS':
            return 1.80
        elif modelo == 'MLS':
            return 2.10
        elif modelo == 'MCE':
            return 2.90
        elif modelo == 'MLE':
            return 3.20
        else:       # Mensagem de erro caso digite opção errada
            print('\nEscolha inválida! Entre com o modelo novamente.\n')

# Função que pergunta a quantidade de camisetas
def num_camisetas():

    while True:
        try:
            print('\nEntre com o número de camisetas: ')
            quantidade = int(input('>>: '))
            # Condições de desconto
            if quantidade < 20:
                return quantidade
            if quantidade < 200:
                return quantidade * 0.95 # desconto de 5%
            if quantidade < 2000:
                return quantidade * 0.97 # desconto de 7%
            if quantidade <= 20000:
                return quantidade * 0.88 # desconto de 12%
            else:
                print('\nNão aceitamos tantas camisetas de uma vez!\n') 
        except:
            print('\nValor inválido, digite novamente.\n') # mensagem de entrada inválida

# Função que pergunta o tipo de frete
def frete():

    while True:
        try:        # opção de entrada pro usuário
            print('\n1 - Frete por trasnportadora - R$ 100,00')
            print('2 - Frete por Sedex - R$ 200,00')
            print('0 - Retirar pedido na fábrica - R$ 0,00')
            print('Escolha o tipo de Frete:')

            opcao = int(input('>> '))

            if opcao == 1:
                return 100.00  #
            if opcao == 2:
                return 200.00
            if opcao == 0:
                return 0.00
            else:
                print('\nOpcão inválida! Tente novamente\n')
        except:
            print('\nValor inválido. Digite novamente\n')

# programa principal
preco_modelo = escolha_modelo()
quantidade = num_camisetas()
valor_frete = frete()

total = (preco_modelo * quantidade) + valor_frete
print(f'\nTotal a pagar: R$ {total:.2f} \n(Modelo: {preco_modelo:.2f} x Quantidade(com desconto) = {quantidade:.0f} + Frete: {valor_frete:.2f}')
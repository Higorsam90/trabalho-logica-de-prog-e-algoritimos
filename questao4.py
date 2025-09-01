print('*Seja bem-vindo Empresa Higor Rocha*\n')


# lista para armazenar funcionários
lista_funcionarios = []
id_global = 5345961
# Função que recebe o cadastro do funcionário
def cadastrar_funcionario(id): # recebe id como argumento
    print('-'* 10, 'MENU CADASTRAR FUNCIONÁRIO', '-'* 10)
    nome = input('Digite o nome do Funcionário: ')
    setor = input('Digite o setor do Funcionário: ')
    salario = float(input('Digite o salário do Funcionário: '))

    funcionario = { # Dicionário que recebe e armazena as informações do funcionário
        'id': id,
        'nome': nome,
        'setor': setor,
        'salario': salario,
    }
    # adiciona o funcionário na lista
    lista_funcionarios.append(funcionario.copy())
    print('\nFuncionário cadastrado com sucesso!\n')

def consultar_funcionarios():
    while True: # laço de repetição para o menu de consultas
        print('\nEscolha a opção desejada:')
        print('1 - Consultar Todos')
        print('2 - Consultar por ID')
        print('3 - Consultar por Setor')
        print('4 - Retornar ao menu')

        opcao = input('>> ')

        if opcao == '1':
            print('\n------ Lista de Funcionários ------')
            for f in lista_funcionarios:
                print(f'\nId: {f['id']}')
                print(f'Nome: {f['nome']}')
                print(f'Setor: {f['setor']}')
                print(f'Salario: {f['salario']}')
        # faz a varredura e busca po id
        elif opcao == '2':
            try:
                busca_id = int(input('Informe o ID do funcionário: '))
                encontrado = False 
                for f in lista_funcionarios:
                    if f['id'] == busca_id: # verifica a lista e compara o id
                        print(f'\nId: {f['id']}')
                        print(f'Nome: {f['nome']}')
                        print(f'Setor: {f['setor']}')
                        print(f'Salario: {f['salario']}')
                        encontrado = True
                if not encontrado:
                    print('\nFuncionário não encontrado')
            except:
                print('ID inválido')
        # Faz a varredura e busca por setor
        elif opcao == '3':
            setor_busca = input('Informe o setor: ').strip().lower()
            encontrados = [f for f in lista_funcionarios if str(f['setor']).lower() == setor_busca.lower()]
            if encontrados:
                for f in encontrados:
                      print(f'\nId: {f['id']}')
                      print(f'Nome: {f['nome']}')
                      print(f'Setor: {f['setor']}')
                      print(f'Salario: {f['salario']}')
            else:
                print('Nunhum funcionário encontrado neste setor!\n')

        elif opcao == '4':
            return # Retorna ao menu principal
        
        else:
            print('Opção inválida! tente novamente.\n')

def remover_funcionario(): # Função remover funcionário
    try:
        id_remover = int(input('Informe o ID do funcionário a ser removido: '))
        for f in lista_funcionarios:
            if f['id'] == id_remover:
                lista_funcionarios.remove(f)
                print('Funcionário removido com sucesso!\n')
                return
        print('ID inválido!')
    except:
        print('ID inválido')

while True:
    print('-'* 16, 'MENU PRINCIPAL','-'* 16)
    print('1 - Cadastrar Funcionário')
    print('2 - Consultar Funcionário')
    print('3 - Remover FUncionário')
    print('4 - Encerrar Programa')

    escolha = input('>> ')
# Condicões do menu prinipal
    if escolha == '1':
        cadastrar_funcionario(id_global)
        id_global += 1

    elif escolha == '2':
        consultar_funcionarios()

    elif escolha == '3':
        remover_funcionario()

    elif escolha == '4':
        print('Encerrando o programa...')
        break
    else:
        print('Opção Inválida! tente novamente.\n')

        '''I. mensagem com o seu nome e sobrenome 

        J.um cadastro de 3 funcionários (sendo 2 deles no mesmo setor) 

        K.uma consulta de todos os funcionários 

        L.uma consulta por código (id) de um dos funcionários 

        M.uma consulta por setor em que 2 funcionários sejam do mesmo setor 

        N.uma remoção de um dos funcionários seguida de 
        uma consulta de todos os funcionários 
        '''
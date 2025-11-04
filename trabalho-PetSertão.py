cliente = [['osvaldo', 'cliente111']]
adm = [['denis','adm']]
produtos = ['ração de cachorro R$30', 'vara de pesca R$80', 'sela para cavalo R$300', 'ração bovina R$90', 'peixe domestico R$50', 'sementes para plantação R$25']
serviços = ['banho e tosa R$35 ', 'vacinação de pet R$70', 'consulta veterinaria em domicilio R$50', 'serviço de cuidados equino R$150']
rurais = ['coletagem de amostras no campo R$70', 'micro chipagem de animais R$150', 'implementaçao de baias, currais e sistemas de manejo de animais R$200-R$450', 'treinamento com ferramentas de manejo R$100', 'cursos para produtores no campo R$100-R$250', 'cursos intrutivos sobre plantaçoes RS100-R$200']

while True:
    print('-Bem vindo ao petSertão-')
    print('ralize o login para acessar os serviços')
    print('1 - fazer login como cliente')
    print('2 - fazer login como administrador')
    print('0 - sair do programa')
    opcao = input('Digite sua opçao: ')
    if (opcao == '0'):
        break

    elif (opcao == '1'):
        login = input('login: ')
        senha = input('senha: ')
        confirm = []
        confirm.insert(0, [login, senha])
        if [login,senha] in cliente:
            print(f'bom ver voce de novo, {login}')

        else:
            print('voce ainda não e cliente, cadastre-se agora: ')
            login = input('crie um login: ')
            senha = input('crie uma senha: ')
        if len(login.strip()) != 0 and len(senha.strip()) != 0:
            cliente.insert(0, [login, senha])
            while opcao != 0:
                print('-seja bem vindo ao PetSertão-')
                print('1 - produtos a venda')
                print('2 - serviços disponiveis')
                print('3 - atendimentos rurais e treinamentos')
                print('0 - sair')
                opcao = input('oque voce deseja fazer: ')
                if opcao == '1':
                    print('=== lista de produtos ===')
                    acao = 0
                    for o in produtos:
                        acao += 1
                        print(f'{acao} - {o}')
                    escolha = input('qual produto voce quer comprar? ')
                    print(f'voce escolheu: {escolha}')
                    local = input('aonde o produto deve ser entregue? ')
                    print(f'o local de entrega e: {local}')
                    if escolha == 0:
                        print('produto invalido')
                    else:
                      pag = input('como voce quer pagar? ')
                    print('pagamento feito, seu produto sera entregue no local informado em breve, obrigado pela preferencia')

                elif opcao == '2':
                    print('=== lista de serviços ===')
                    acao = 0
                    for o in serviços:
                        acao += 1
                        print(f'{acao} - {o}')
                    servico = input('qual seviço voce quer marcar? ')
                    print(f'voce escolheu: {servico}')
                    dia = input('qual dia voce quer ser atendido? ')
                    print(f'voce escolheu ser atendido: {dia}')
                    if servico == 0:
                        print('serviço invalido')
                    else:
                        pag = input('como voce quer pagar? ')
                        print('pagamento feito, seu atendimento foi agendado para o dia marcado, obrigado pela preferencia')
                elif opcao == '3':
                    print('=== lista de atendimentos rurais')
                    print('OBS: alguns serviços não tem taxa de locomoçao aplicada')
                    acao = 0
                    for o in rurais:
                        acao += 1
                        print(f'{acao} - {o}')
                    rurais = input('qual atendimento e de seu interese? ')
                    print(f'voce escolheu: {rurais}')
                    sitio = input('informe a região aonde sera feito o atendimento: ')
                    print(f'o região do atendimento sera: {sitio}')
                    if sitio == 0:
                        print('o local e invalido')
                    else:
                        horario = input('diga o horario no qual a visita sera feita: ')
                        print('seu atendimento foi marcado no local e hora informados, o pagamento sera combinado no local com base nos valores informados previamente')

        else:
            print('login ou senha invalido')
    elif (opcao == '2'):
        login = input('login: ')
        senha = input('senha: ')
        confirm = []
        confirm.insert(0, [login, senha])
        if [login,senha] in adm:
            print(f'seja bem vindo de volta, {login}')
        else:
            print('voce ainda não possui um login de administrador, cadastre-se agora: ')
            login = input('crie um login: ')
            senha = input('crie uma senha: ')
        if len(login.strip()) != 0 and len(senha.strip()) != 0:
            while opcao != 0:
                print('--Menu do administrador--')
                print('1 - gerenciar produtos')
                print('2 - gerenciar serviços')
                print('0 - sair')
                opcao = input('oque voce quer alterar: ')
                if opcao == '1':
                    print('=== lista de produtos ===')
                    acao = 1
                    for i in produtos:
                        print(f'{acao} - {i}')
                        acao += 1
                    while opcao != 0:
                        print('1 - remover produto')
                        print('2 - adicionar produto')
                        print('3 - listar produto')
                        print('4 - alterar produto')
                        print('0 - sair')
                        opcao = input('oque voce quer modificar: ')
                        acao = 0
                        if opcao == 1:
                            for i in produtos:
                                acao += 1
                                print(f'{acao} - {i}')

                            remo = input('qual produto voce quer remover; ')





# Programa de Vagas Disponíveis para controle interno em Empresa de RH #

#Nome empresas, vagas, quantidade e status usando listas []

empresas= ['ABC Indústria', 'Ótica Visão de Ouro', 'Supermercado Leve', 'Kayla Confecções', 'Clínica Odonto Master']
vagas = ['Operador de Máquina', 'Vendedor(a)', 'Assistente de E-commerce', 'Auxiliar de Serviços Gerais', 'Dentista']
quantidade = ['10', '2', '3', '1', '1']
status = ['recrutando', 'recrutanto', 'recrutando', 'cadidata Maria em teste', 'vaga encerrada']

#Tela de cadastro de novas vagas:

while True: #O WHILE cria a opção de menu
    print('\n*--- MENU DE SELEÇÃO ---*')
    print('1. Ver lista de vagas')
    print('2. Cadastrar uma nova vaga')
    print('3. Alterar status de uma vaga')  
    print('4. Sair do programa')
    opcao = input('Escolha uma opção: ')
    
    if opcao == '1': #se 1 for verdadeira:
        #Ver a lista de vagas:
        print('\n' + "="*95)
        print(f'{'EMPRESA':<25} | {'VAGAS':<6} | {'CARGO':<30} | {'STATUS'}') # <-- com essas opções
        print('='*95)
        for i in range(len(empresas)):
            print(f'{empresas[i]:<25} | {quantidade[i]:<6} | {vagas[i]:<30} | {status[i]}') # <-- com esse alinhamento
        print("="*95)
        
    elif opcao == '2': #elif: se a opção 2 é verdadeira:
        #Se escolher 2 (cadastrar uma nova vaga):
        print("\n*--- CADASTRO DE NOVA VAGA ---*")
        nova_empresa = input('Nome da empresa: ')
        novo_cargo = input('Nome da vaga ou cargo: ')
        nova_quantidade = input('Quantidade necessária: ') 
        o_status = input('Qual o status da vaga: ')

        #Adicionar a nova informação ao final da lista usando APPEND:
        empresas.append(nova_empresa)
        vagas.append(novo_cargo)
        quantidade.append(nova_quantidade)
        status.append(o_status)
        print("\nShow! Vaga cadastrada com sucesso!")

        #Depois ele repete o código de exibição para ver a alteração da vaga:
        print('\n=== LISTA ATUALIZADA DE VAGAS ===')
        print("="*95)
        print(f"{'EMPRESA':<25} | {'VAGAS':<6} | {'CARGO':<30} | {'STATUS'}")
        print("="*95)
        for i in range(len(empresas)):
            print(f'{empresas[i]:<25} | {quantidade[i]:<6} | {vagas[i]:<30} | {status[i]}')
        print("="*95)

    elif opcao == '3': #elif: se 3 for verdadeira:
        #Ele altera o status da vaga
        print('\n*--- ALTERAR STATUS DA VAGA ---*')
        empresa_busca = input('Digite o nome da empresa: ')
        
        vaga_encontrada = False
        
        for i in range(len(empresas)): #1° O for vai procurar a empresa na lista:
            if empresas[i].lower() == empresa_busca.lower():
                print(f'\nVaga encontrada: {vagas[i]} na empresa {empresas[i]}')
                print(f'Status atual: {status[i]}')
                
                # Pede o novo status e substitui na lista exatamente na posição [i]
                novo_status = input("Digite o novo status para esta vaga: ")
                status[i] = novo_status #[i] no status da empresa selecionada

                print('\nShow! Status atualizado com sucesso!')
                vaga_encontrada = True
                break  #Aqui ele vai parar assim que ele alterar o status
                
        if not vaga_encontrada: #se não 
            print('\nEmpresa não encontrada na lista. Verifique a grafia, bocó.')
        
    elif opcao == '4': #se verdadeira
        #Se escolher 4 (quebra o loop e fecha o programa):
        print("Valeu. Hasta Luego!")
        break
    
    #E opção, caso alguém digite algo elém dos números abaixo:
    else:
        print("Opção inválida! Digite apenas 1, 2, 3 ou 4, seu bocó!")
#Ex.5 Utilizando a biblioteca heapq, crie um sistema de cadastro de pessoas e carros.
#Onde 1.cadastrar cliente, 2.atender cliente, 3.sair da estrutura.
#1.Solicite, nome,carro,tipo de serviço e prioridade.
#2.Atender os clientes com prioridade de serviço.
#3.Sair da estrutura.

import heapq

# Lista que será usada como fila de prioridade (heap)
fila_prioridade = []

# Contador para manter a ordem de chegada em prioridades iguais
contador = 0

while True:
    print("\n1 - Cadastrar cliente")
    print("2 - Atender cliente")
    print("3 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        # Cadastro do cliente
        nome = input("Digite o nome: ")
        carro = input("Digite o carro: ")
        servico = input("Digite o tipo de serviço: ")
        prioridade = int(input("Digite a prioridade (menor número = maior prioridade): "))

        # Cria uma tupla com prioridade, contador e dados
        cliente = (prioridade, contador, nome, carro, servico)

        # Adiciona na fila de prioridade
        heapq.heappush(fila_prioridade, cliente)

        contador += 1  # Garante ordem de chegada
        print("Cliente cadastrado com sucesso!")

    elif opcao == "2":
        # Atendimento do cliente com maior prioridade
        if fila_prioridade:
            cliente = heapq.heappop(fila_prioridade)

            print("\nAtendendo cliente:")
            print(f"Nome: {cliente[2]}")
            print(f"Carro: {cliente[3]}")
            print(f"Serviço: {cliente[4]}")
            print(f"Prioridade: {cliente[0]}")
        else:
            print("Nenhum cliente na fila.")

    elif opcao == "3":
        print("Encerrando o sistema...")
        break

    else:
        print("Opção inválida! Tente novamente.")
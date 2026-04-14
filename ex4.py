#Ex.4 Crie uma estrutura para solicitar 4 informações do cliente
#(nome, idade, cpf e prioridade). Insira estas sublistas em uma lista.
#Após isso, ordene as sublistas por ordem de prioridade e atenda pela ordem de prioridade.

# Cria uma lista vazia para armazenar os dados dos clientes
lista_completa = []

# Laço FOR para cadastrar 4 clientes
for i in range(4):
    nome = input("Digite nome: ")  # Solicita o nome
    idade = input("Digite a idade: ")  # Solicita a idade
    cpf = input("Digite o CPF: ")  # Solicita o CPF
    prioridade = int(input("Digite prioridade: "))  # Solicita a prioridade (número)

    # Cria uma lista com todos os dados do cliente
    var_completa = [nome, idade, cpf, prioridade]

    # Adiciona essa lista dentro da lista principal
    lista_completa.append(var_completa)

    # Mostra a lista atualizada a cada cadastro
    print(lista_completa)
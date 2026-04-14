#Ex.3 Mostre um exemplo de uma estrutura com fila utlizando estrutura de repetição while ou for
#para solicitar nome e idade para 5 clientes. Atenda os clientes por ordem de idade
#(maior idade -> maior prioridade/menor idade -> menor prioridade)

# Cria uma lista vazia que irá armazenar nome e idade dos clientes
lista_completa = []

# Laço FOR para cadastrar 2 clientes
for i in range(2):
    nome = input("Digite seu nome: ")  # Solicita o nome
    idade = int(input("Digite a idade: "))  # Solicita a idade

    nome_idade = [nome, idade]  # Cria uma lista com nome e idade
    lista_completa.append(nome_idade)  # Adiciona na lista principal
    print(lista_completa)  # Mostra a lista após cada inserção

# Ordena a lista original pela idade (do maior para o menor)
# key = lambda x: -x[1] → usa a idade (posição 1) e o sinal negativo inverte a ordem
lista_completa.sort(key=lambda x: -x[1])
print(lista_completa)

# Cria uma nova lista ordenada sem alterar (em teoria) a original
# sorted() retorna uma nova lista já ordenada
lista_ordenada = sorted(lista_completa, key=lambda x: -x[1])
print(lista_ordenada)

# Atende os clientes em ordem (do mais velho para o mais novo)
while lista_ordenada:
    atender = lista_ordenada.pop(0)  # Remove o primeiro da lista (FIFO)
    print(atender)  # Mostra o cliente atendido

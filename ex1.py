# Ex.1 Mostre um exemplo de uma estrutura com fila e pilha utlizando
#estrutura de repetição while e for para solicitar e atender 8 clientes.

# Cria uma lista vazia para armazenar os clientes
lista_cliente = []

# Inicializa a variável de controle
i = 0

# Estrutura de repetição para cadastrar 8 clientes
while i < 8:
    nome = input("Digite nome:")  # Solicita o nome do cliente
    lista_cliente.append(nome)    # Adiciona o nome na lista
    i += 1                        # Incrementa o contador
    print(lista_cliente)          # Mostra a lista atualizada a cada inserção

# Estrutura de repetição para atender os clientes
while lista_cliente:
    cliente = lista_cliente.pop()  # Remove o último cliente da lista (LIFO - pilha)
    print(f"Atendendo cliente {cliente}!")  # Exibe o cliente sendo atendido
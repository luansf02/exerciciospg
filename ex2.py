#Ex.2 Mostre um exemplo de uma estrutura com fila utlizando estrutura de repetição
#while ou for para solicitar nome e idade para 5 clientes.
#Atenda os clientes por ordem de chegada.

#Fila de clientes
fila = []

#Cadastro de 5 clientes usando FOR
for i in range(5):
    nome = input(f"Digite o nome do {i + 1}º cliente: ")
    idade = int(input(f"Digite a idade do {i + 1}º cliente: "))

    cliente = {"nome": nome, "idade": idade}
    fila.append(cliente)  #adiciona na fila

print("\nFila de clientes formada:")
for c in fila:
    print(f"Nome: {c['nome']} | Idade: {c['idade']}")

#Atendimento por ordem de chegada usando WHILE
print("\nAtendimento dos clientes:")
while fila:
    cliente = fila.pop(0)  #remove o primeiro da fila (FIFO)
    print(f"Atendendo: {cliente['nome']} ({cliente['idade']} anos)")














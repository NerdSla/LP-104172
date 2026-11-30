from dataclasses import dataclass
import os
os.system('cls')

@dataclass
class Clientes:
    nome: str
    idade: int
    altura: float

QUANTIDADE_CLIENTES = 2
ARQUIVO = "dados_cliente.csv"
lista_clientes = []

def salvar_cliente(cliente):
    # Salvando um arquivo
    with open(ARQUIVO, "a") as arquivo_clientes:
        for cliente in lista_clientes:
            arquivo_clientes.write(f'{cliente.nome}, {cliente.idade}, {cliente.altura}\n')
            print('Cliente salvo com sucesso! \n')

def ler_dados_cliente():
    # Lendo um arquivo.
    arquivo = 'dados_clientes.csv'
    with open(ARQUIVO, "r") as arquivos_clientes:
        for linha in arquivos_clientes:
            nome, idade, altura = linha.strip().split(',')
            lista_clientes.append(Clientes(
                nome=nome, idade=int(idade), altura=float(altura)
            ))
    print('\nExibindo dados dos clientes: ')
    for cliente in lista_clientes:
        print(f'Nome: {cliente.nome}')
        print(f'Idade: {cliente.idade}')
        print(f'Altura: {cliente.altura}')
        print(f'='*15)

novo_cliente = Clientes(
    nome = input('Digite seu nome: '),
    idade = int(input('Digite sua idade: ')),
    altura = float(input('Digite sua altura: '))
)
lista_clientes.append(novo_cliente)

salvar_cliente(lista_clientes)
ler_dados_cliente()
import csv 
import os

dados = []

while True:
    nome = input("Digite o nome do aluno: ")
    nota = float(input("digite a nota do aluno: "))
    aluno = {'nome': nome, 'nota': nota}
    dados.append(aluno)
    while True:
        escolha = input('Gostaria de adicionar mais um aluno? (s/n)')
        escolha = escolha.lower()
    
        if escolha == 's':
            continue
        elif escolha == 'n':
            break
        else:
            print("Resposta inválida, tente novamente...")
    break

with open('exercicios/alunos.csv', mode='w', newline='', encoding='utf-8') as f:
    colunas = ['nome', 'nota']

    escritor = csv.DictWriter(f, fieldnames=colunas)

    escritor.writeheader()
    escritor.writerows(dados)

with open('exercicios/alunos.csv', mode='r', encoding='utf-8') as f:
    leitor = csv.DictReader(f)

    for linha in leitor:
        if nota >= 7 and nota <= 10:
            print(linha)
        




        


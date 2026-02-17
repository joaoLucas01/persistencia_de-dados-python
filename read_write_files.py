import csv
import json

#escrever um arquivo usando a função open()

#escreve arquivo txt
with open('dados.txt', 'w') as f:
    f.write('Ola, mundo!')

#lê arquivo txt
with open('dados.txt', 'a') as f:
    f.write('\nultima linha')

#adiciona no final
print('dados.txt')
with open('dados.txt', 'r') as f:
    conteudo = f.read()
    print(conteudo)

#escreve arquivo csv
with open('dados.csv', 'w') as f:
    escritor = csv.writer(f)
    escritor.writerow(['nome', 'idade', 'altura'])
    escritor.writerow(['Ana', '32', '1.65'])

#lê arquivo csv
print('\ndados.csv')
with open('dados.csv', newline='') as f:
    leitor = csv.reader(f)
    for linha in leitor:
        print(linha)

dados = {
    'nome': 'Ana',
    'idade': 32,
    'altura': '1.65'
    }

#cria arquivo json
with open('dados.json', 'w') as f:
    json.dump(dados, f)

#lê arquivo json
print('\ndados.json')
with open('dados.json', 'r') as f:
    dados_lidos = json.load(f)
    print(dados_lidos)
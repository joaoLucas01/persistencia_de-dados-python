import json
import os

CAMINHO = 'cadastro/usuarios.json'

# carregar antigos
if os.path.exists(CAMINHO):
    with open(CAMINHO, 'r') as f:
        dados = json.load(f)
else:
    dados = []

def adicionar_usuario(nome, idade):
    dados.append({'nome': nome, 'idade': idade})

nome = input('Qual seu nome? ')
idade = int(input('Quantos anos vc tem? '))

adicionar_usuario(nome, idade)
print("vc foi cadastrado em nosso sistema")

# salvar tudo de novo (correto)
with open(CAMINHO, 'w') as f:
    json.dump(dados, f, indent=4)

with open('cadastro/usuarios.txt', 'a') as f:
    f.write(f'nome: {nome}\n')
    f.write(f'idade: {idade}\n\n')



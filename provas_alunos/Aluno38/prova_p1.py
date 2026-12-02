"""
Prova P1 - Tópicos Essenciais para Programação (parte Python)

INSTRUÇÕES
- Responda apenas nos locais indicados (variável `resposta_1` e função `alunos_aprovados`).
- Não altere o enunciado nem a função `_testes`.
- Para conferir sua solução, execute o arquivo:  python prova_p1.py
- Ao terminar, salve como  prova_p1_SEUNOME.py  e envie o arquivo.
"""

NOME = "Letícia Gomes de Lacerda Quintans."       # preencha com seu nome completo
MATRICULA = "20172069029"  # preencha com sua matrícula


# ---------------------------------------------------------------------------
# QUESTÃO 1
#
# Explique, com suas palavras, a diferença entre uma LISTA e um DICIONÁRIO
# em Python. Dê um exemplo de situação em que usaria cada um e mostre um
# pequeno trecho de código criando e acessando um elemento de cada estrutura.
# ---------------------------------------------------------------------------

#resposta_1 =  A lista é uma coleção ordenada de itens, cada item tem uma posição (inicial 0), e é por essa posição que eu tenho acesso ao elemento. 
#Esses itens podem se repetir e eu posso alterar depois de criada. Geralmente deve ser usada quando se tem vários valores em que a ordem importa.
notas = [8.0, 7.0, 9.0]
print(notas[1]) #(o print mostaria a nota 7.0)  

#O dicionário guarda pares de chaves e valores, e é acessado pela chave, não pela posição, onde as chaves não se repetem.
#É utilizado quando quero desccrever algo com dados nomeados, como nome, idade, curso, etc.
aluno = {"nome": "Letícia", "idade": 29, "curso": "SPI"}
print(aluno["nome"]) #(joga na tela o nome Letícia)


# ---------------------------------------------------------------------------
# PROBLEMA 1
#
# Uma turma é representada por uma lista de dicionários. Cada dicionário
# tem o nome do aluno e a lista com as notas dele:
#
#   alunos = [
#       {"nome": "Carla", "notas": [7.0, 8.0, 9.0]},
#       {"nome": "Bruno", "notas": [5.0, 6.0]},
#   ]
#
# Implemente a função `alunos_aprovados`, que recebe essa lista e uma média
# mínima, e devolve uma lista com os NOMES dos alunos aprovados, em ordem
# alfabética.
#
# Regras:
#   - Um aluno é aprovado se a média aritmética das suas notas for maior
#     ou igual a `media_minima`.
#   - Um aluno sem nenhuma nota (lista vazia) é considerado reprovado.
#   - Se ninguém for aprovado, ou se a lista de alunos estiver vazia,
#     devolva uma lista vazia.
#   - A média mínima padrão é 6.0.
#
# Serão avaliados: a lógica, o tratamento dos casos especiais e a clareza
# do código.
# ---------------------------------------------------------------------------

def alunos_aprovados(alunos, media_minima=6.0):
    aprovados = []
    for aluno in alunos:
        notas = aluno["notas"]
        if len(notas) > 0:
            media = sum(notas) / len(notas)
            if media >= media_minima:
                aprovados.append(aluno["nome"])
        else:
            "Aluno sem notas é reprovado: não entra em aprovados"
           

    return sorted(aprovados)

# ---------------------------------------------------------------------------
# TESTES (não altere esta parte)
# ---------------------------------------------------------------------------

def _testes():
    alunos = [
        {"nome": "Carla", "notas": [7.0, 8.0, 9.0]},  # média 8.0
        {"nome": "Bruno", "notas": [5.0, 6.0]},       # média 5.5
        {"nome": "Ana", "notas": [6.0, 6.0, 6.0]},    # média 6.0
        {"nome": "Davi", "notas": []},                # sem notas
    ]

    assert alunos_aprovados(alunos) == ["Ana", "Carla"], "Falhou: média mínima padrão"
    assert alunos_aprovados(alunos, media_minima=8.0) == ["Carla"], "Falhou: média mínima 8.0"
    assert alunos_aprovados(alunos, media_minima=9.5) == [], "Falhou: ninguém aprovado"
    assert alunos_aprovados([]) == [], "Falhou: lista de alunos vazia"
    print("Todos os testes passaram!")


if __name__ == "__main__":
    _testes()

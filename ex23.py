def classi_aluno(nota):
    if nota >= 7:
        return "aprovado"
    elif nota >= 5 and nota < 7:
        return "recuperação"
    else:
        return "reprovado"

def media_aluno(qtdalunos, somanota):
    media = somanotas / qtdalunos
    return media

alunos = []
aprovados = []
reprovados = []
recuperacao = []
somanotas = 0

while True:
    nome = input("digite seu nome: (Sair para fechar): ").lower()
    if nome == "sair":
        break
    try:
        idade = int(input("digite sua idade: "))
        if idade < 0:
            print("digite um valor valido")
            continue
    except ValueError:
        print("digite um valor numerico")
        continue
    try:
        nota = float(input("digite sua nota: "))
        if nota < 0 or nota > 10:
            print("digite um valor entre 0 e 10")
            continue
    except ValueError:
        print("digite um valor numerico")
        continue

    aluno = {
        "nome": nome,
        "idade": idade,
        "nota": nota,
        "status": classi_aluno(nota)
    }

    alunos.append(aluno)

    somanotas += nota

for aluno in alunos:
    if aluno["status"] == "reprovado":
        reprovados.append(aluno)
    elif aluno["status"] == "aprovado":
        aprovados.append(aluno)
    else:
        recuperacao.append(aluno)


maior = alunos[0]
menor = alunos[0]
for aluno in alunos:
    if aluno["nota"]>maior["nota"]:
        maior = aluno
    elif aluno["nota"]<menor["nota"]:
        menor = aluno

    print(f"""
    Aluno: {aluno["nome"].capitalize()}
    Nota: {aluno["nota"]}
    Situação: {aluno["status"]}""")
    
print(f"""
    Média da turma: {media_aluno(len(alunos), somanotas):.2f}
    Aprovados: {len(aprovados)}
    Reprovados: {len(reprovados)}
    Recuperação {len(recuperacao)}
    Maior nota {maior["nota"]}
    Menor nota {menor["nota"]}
""")
print(f"helo wold")
print(f"============================================================================") 
print(f"                              IFCE-Maranguape. ")
#print(f"=================================")


# Tupla com os cursos disponíveis (imutáveis)
cursos = ("D02", "D03", "D04", "D07", "D08", "D10")

# Conjunto de disciplinas obrigatórias (não aceita repetição)
disciplinas_obrigatorias = {"D01", "D05", "D06", "D09"}

# Dicionário de alunos (nome -> lista de notas)
alunos = {
    "20230001": {"nome": "Ana Beatriz da Silva", "disciplinas": {"D01","D02","D04","D05","D08","D09"}, 
                 "notas": {"D01":[8.7,9.1], "D02":[7.9,8.3], "D04":[8.0,8.5], "D05":[7.8,8.2], "D08":[9.0,8.7], "D09":[7.5,8.0]}},
    "20230002": {"nome": "João Luiz Pereira", "disciplinas": {"D01","D03","D05","D07","D09"}, 
                 "notas": {"D01":[6.5,7.2], "D03":[8.8,9.0], "D05":[7.5,7.9], "D07":[7.2,7.6], "D09":[8.1,8.5]}},
    "20230003": {"nome": "Carla Fernanda Santos", "disciplinas": {"D02","D03","D05","D06","D08","D10"}, 
                 "notas": {"D02":[9.0,8.5], "D03":[8.9,9.2], "D05":[7.8,8.0], "D06":[8.3,8.7], "D08":[8.5,8.9], "D10":[7.3,7.8]}},
    "20230004": {"nome": "Carlos Eduardo Souza", "disciplinas": {"D02","D04","D07","D09","D10"}, 
                 "notas": {"D02":[7.5,8.0], "D04":[8.1,7.9], "D07":[6.8,7.0], "D09":[7.7,8.1], "D10":[8.2,8.5]}},
}

# ==============================
# Funções
# ==============================

# Função para calcular média
def calcular_media(notas):
    return sum(notas) / len(notas)

# Função para mostrar informações de um aluno
def mostrar_aluno(nome):
    if nome in alunos:
        notas = alunos[nome]
        media = calcular_media(notas)
        print(f"\nAluno: {nome}")
        print(f"Notas: {notas}")
        print(f"Média: {media:.2f}")
        if media >= 7:
            print("Situação: Aprovado ")
        else:
            print("Situação: Reprovado ")
    else:
        print("Aluno não encontrado.")

# ==============================
# Programa Principal
# ==============================

print("============================ (R)SysAcademyc-2025 ===========================")
print("Cursos disponíveis:", cursos)
print("Disciplinas obrigatórias:", disciplinas_obrigatorias)

while True:
    print("\nMenu:")
    print("1 - Listar todos os alunos")
    print("2 - Consultar aluno específico")
    print("3 - Mostrar todos aprovados")
    print("4 - Mostrar todos reprovados")
    print("5 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        print("\n--- Lista de Alunos ---")
        for nome in alunos.keys():
            print("-", nome)

    elif opcao == "2":
        nome = input("Digite o nome do aluno: ").capitalize()
        mostrar_aluno(nome)

    elif opcao == "3":
        print("\n--- Alunos Aprovados ---")
        for nome, notas in alunos.items():
            if calcular_media(notas) >= 7:
                print(nome)

    elif opcao == "4":
        print("\n--- Alunos Reprovados ---")
        for nome, notas in alunos.items():
            if calcular_media(notas) < 7:
                print(nome)

    elif opcao == "5":
        print("Encerrando o sistema...")
        break

    else:
        print("Opção inválida! Tente novamente.")
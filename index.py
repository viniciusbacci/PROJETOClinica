# === SISTEMA CLÍNICA VIDA+ ===
# Desenvolvido para o Projeto Integrado

pacientes = []  # lista que armazenará dicionários de pacientes


def cadastrar_paciente():
    print("\n--- CADASTRO DE PACIENTES ---")
    nome = input("Nome do paciente: ")
    try:
        idade = int(input("Idade: "))
    except ValueError:
        print("Idade inválida! Informe apenas números.")
        return

    telefone = input("Telefone: ")

    paciente = {"nome": nome, "idade": idade, "telefone": telefone}
    pacientes.append(paciente)
    print("Paciente cadastrado com sucesso!")


def ver_estatisticas():
    print("\n--- ESTATÍSTICAS DA CLÍNICA ---")

    if not pacientes:
        print("Nenhum paciente cadastrado ainda!")
        return

    total = len(pacientes)
    media = sum(p["idade"] for p in pacientes) / total
    mais_novo = min(pacientes, key=lambda p: p["idade"])
    mais_velho = max(pacientes, key=lambda p: p["idade"])

    print(f"Total de pacientes cadastrados: {total}")
    print(f"Idade média dos pacientes: {media:.2f} anos")
    print(f"Paciente mais novo: {mais_novo['nome']} ({mais_novo['idade']} anos)")
    print(f"Paciente mais velho: {mais_velho['nome']} ({mais_velho['idade']} anos)")


def buscar_paciente():
    print("\n--- BUSCA DE PACIENTE ---")
    nome_busca = input("Digite o nome do paciente que deseja buscar: ")

    encontrados = [p for p in pacientes if nome_busca.lower() in p["nome"].lower()]

    if encontrados:
        print("\nPacientes encontrados:")
        for p in encontrados:
            print(f"Nome: {p['nome']} | Idade: {p['idade']} | Telefone: {p['telefone']}")
    else:
        print("Nenhum paciente encontrado com esse nome.")


def listar_pacientes():
    print("\n--- LISTA DE PACIENTES ---")

    if not pacientes:
        print("Nenhum paciente cadastrado.")
        return

    for i, p in enumerate(pacientes, start=1):
        print(f"{i}. Nome: {p['nome']} | Idade: {p['idade']} | Telefone: {p['telefone']}")


# --- MENU PRINCIPAL ---
while True:
    print("\n=== SISTEMA CLÍNICA VIDA+ ===")
    print("1. Cadastrar paciente")
    print("2. Ver estatísticas")
    print("3. Buscar paciente")
    print("4. Listar todos os pacientes")
    print("5. Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        cadastrar_paciente()
    elif opcao == "2":
        ver_estatisticas()
    elif opcao == "3":
        buscar_paciente()
    elif opcao == "4":
        listar_pacientes()
    elif opcao == "5":
        print("Encerrando o sistema... Até mais!")
        break
    else:
        print("Opção inválida, tente novamente.")

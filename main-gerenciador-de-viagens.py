import json

ARQUIVO = "viagens.json"

# ----------------------
# PERSISTÊNCIA
# ----------------------

def carregar_dados():
    try:
        with open(ARQUIVO, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return[]
    except json.JSONDecodeError:
        print("Erro ao ler arquivo. Iniciando lista vazia.")
        return[]


def salvar_dados(viagens):
    with open(ARQUIVO, "w") as f:
        json.dump(viagens, f, indent=4)

# ---------------------
# FUNÇÕES AUXILIARES
# ---------------------

def buscar_viagem(viagens, destino):
    for viagem in viagens:
        if viagem["destino"].lower() == destino.lower():
            return viagem
    return None

# --------------------
# FUNÇÕES PRINCIAPAIS
# --------------------

def adicionar_viagens(viagens):
    try:
        quantidade = int(input("Quantas viagens deseja adicionar? "))

        if quantidade <= 0:
            print("Número inválido.")
            return

        for i in range(quantidade):
            destino = input(f"Digite o destino {i + 1}: ").strip()

            if destino == "":
                print("Destino inválido.")
                continue

            if buscar_viagem(viagens, destino):
                print("Essa viagem já existe.")
                continue

            viagens.append({
                "destino": destino,
                "status": "pendente"
            })

            print("Viagem adicionada!")

    except ValueError:
        print("Erro: digite um número válido.")


def listar_viagens(viagens):
    if not viagens:
        print("Nenhuma viagem planejada.")
        return

    print("\n=== Suas viagens ===")
    for i, v in enumerate(viagens, 1):
        print(f"{i}. {v['destino']} - {v['status']}")


def atualizar_viagem(viagens):
    destino = input("Qual viagem deseja atualizar? ")

    viagem = buscar_viagem(viagens, destino)

    if not viagem:
        print("Viagem não encontrada.")
        return

    status = input("Novo status (pendente/concluído): ").lower()

    if status not in ["pendente", "concluido"]:
        print("Status inválido.")
        return

    viagem["status"] = status
    print("Viagem atualizada!")


def remover_viagem(viagens):
    destino = input("Qual viagem deseja remover? ")

    viagem = buscar_viagem(viagens, destino)

    if not viagem:
        print("Viagem não encontrada.")
        return

    viagens.remove(viagem)
    print("Viagem removida!")

def buscar_por_nome(viagens):
    termo = input("Digite um termo para buscar: ").lower()

    encontrados = []

    for v in viagens:
        if termo in v["destino"].lower():
            encontrados.append(v)

    if not encontrados:
        print("Nenhuma viagem encontrada.")

    else:
        print("Resultados:")
        for i, v in enumerate(encontrados, 1):
            print(f"{i}. {v['destino']} - {v['status']}")

def mostrar_stats(viagens):
    if not viagens:
        print("Nenhuma viagem planejada.")
        return

    pendentes = 0
    concluidas = 0

    for v in viagens:
        if v["status"] == "pendente":
            pendentes += 1
        else:
            concluidas += 1

    print("\n=== Estátisticas ===")
    print(f"Pendentes: {pendentes}")
    print(f"Concluídas: {concluidas}")


def sobre():
    print("Autor: Eduarda Werlang")


# ---------------------
# PROGRAMA PRINCIPAL
# ---------------------

print("=== Planejador de Viagens ===")

def main():
    viagens = carregar_dados()

    while True:
        print("\nADD, LIST, UPDATE, DELETE, SEARCH, STATS, ABOUT, QUIT")
        comando = input(">> ").strip().upper()

        if comando == "ADD":
            adicionar_viagens(viagens)
        elif comando == "LIST":
            listar_viagens(viagens)
        elif comando == "UPDATE":
            atualizar_viagem(viagens)
        elif comando == "DELETE":
            remover_viagem(viagens)
        elif comando == "SEARCH":
            buscar_por_nome(viagens)
        elif comando == "STATS":
            mostrar_stats(viagens)
        elif comando == "ABOUT":
            sobre()
        elif comando == "QUIT":
            salvar_dados(viagens)
            print("Dados salvos! Encerrando... Boas viagens!")
            break
        else:
            print("Comando inválido.")

main()
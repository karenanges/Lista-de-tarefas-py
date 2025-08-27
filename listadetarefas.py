import json
import os

ARQUIVO = "tarefas.json"

def carregar_tarefas():
    if os.path.exists(ARQUIVO):
        with open(ARQUIVO, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def salvar_tarefas(tarefas):
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(tarefas, f, indent=4, ensure_ascii=False)

def listar_tarefas(tarefas):
    if not tarefas:
        print("\nNenhuma tarefa encontrada!\n")
    else:
        print("\nSuas tarefas:")
        for i, t in enumerate(tarefas, 1):
            status = "✔️" if t["concluida"] else "❌"
            print(f"{i}. {t['titulo']} [{status}]")
        print()

def adicionar_tarefa(tarefas):
    titulo = input("Digite a nova tarefa: ")
    tarefas.append({"titulo": titulo, "concluida": False})
    salvar_tarefas(tarefas)
    print("✅ Tarefa adicionada!\n")

def concluir_tarefa(tarefas):
    listar_tarefas(tarefas)
    try:
        idx = int(input("Número da tarefa para concluir: ")) - 1
        if 0 <= idx < len(tarefas):
            tarefas[idx]["concluida"] = True
            salvar_tarefas(tarefas)
            print("🎉 Tarefa concluída!\n")
        else:
            print("Número inválido.\n")
    except ValueError:
        print("Entrada inválida.\n")

def remover_tarefa(tarefas):
    listar_tarefas(tarefas)
    try:
        idx = int(input("Número da tarefa para remover: ")) - 1
        if 0 <= idx < len(tarefas):
            removida = tarefas.pop(idx)
            salvar_tarefas(tarefas)
            print(f"🗑️ Tarefa '{removida['titulo']}' removida!\n")
        else:
            print("Número inválido.\n")
    except ValueError:
        print("Entrada inválida.\n")

def menu():
    tarefas = carregar_tarefas()
    while True:
        print("=== MENU ===")
        print("1. Listar tarefas")
        print("2. Adicionar tarefa")
        print("3. Concluir tarefa")
        print("4. Remover tarefa")
        print("5. Sair")

        escolha = input("Escolha: ")

        if escolha == "1":
            listar_tarefas(tarefas)
        elif escolha == "2":
            adicionar_tarefa(tarefas)
        elif escolha == "3":
            concluir_tarefa(tarefas)
        elif escolha == "4":
            remover_tarefa(tarefas)
        elif escolha == "5":
            print("👋 Até mais!")
            break
        else:
            print("Opção inválida!\n")

if __name__ == "__main__":
    menu()
    
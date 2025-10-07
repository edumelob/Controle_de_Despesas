import os

FILE_NAME = "expenses.csv"

def create_file():
    """Cria o arquivo CSV caso não exista"""
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", encoding="utf-8") as f:
            f.write("Descrição,Valor\n")

def add_expense(description, amount):
    """Adiciona uma despesa ao arquivo"""
    with open(FILE_NAME, "a", encoding="utf-8") as f:
        f.write(f"{description},{amount}\n")
    print(f"✅ Despesa '{description}' adicionada com sucesso!")

def list_expenses():
    """Lista todas as despesas"""
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as f:
            lines = f.readlines()[1:]  # Ignora cabeçalho
        if not lines:
            print("Nenhuma despesa registrada.")
            return
        print("\n--- LISTA DE DESPESAS ---")
        for line in lines:
            desc, val = line.strip().split(",")
            print(f"- {desc}: R$ {val}")
    except FileNotFoundError:
        print("Arquivo de despesas não encontrado.")

def total_expenses():
    """Calcula o total das despesas"""
    total = 0
    with open(FILE_NAME, "r", encoding="utf-8") as f:
        lines = f.readlines()[1:]
        for line in lines:
            try:
                _, val = line.strip().split(",")
                total += float(val)
            except ValueError:
                continue
    print(f"\n💰 Total gasto: R$ {total:.2f}")

def menu():
    create_file()

    while True:
        print("\n=== CONTROLE DE DESPESAS ===")
        print("1. Adicionar despesa")
        print("2. Listar despesas")
        print("3. Total gasto")
        print("4. Sair")

        option = input("Escolha uma opção: ")

        if option == "1":
            desc = input("Descrição: ")
            try:
                val = float(input("Valor: R$ "))
                add_expense(desc, val)
            except ValueError:
                print("Digite um valor numérico válido!")
        elif option == "2":
            list_expenses()
        elif option == "3":
            total_expenses()
        elif option == "4":
            print("Saindo... até mais!")
            break
        else:
            print("Opção inválida. Tente novamente.")

if __name__ == "__main__":
    menu()

import json
import os

DATA_FILE = 'pessoas.json'

def carregar_dados():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r') as f:
            return json.load(f)
    return []

def salvar_dados(pessoas):
    with open(DATA_FILE, 'w') as f:
        json.dump(pessoas, f, indent=2)

def criar_pessoa():
    nome = input("Nome: ")
    idade = int(input("Idade: "))
    cpf = input("CPF: ")
    
    pessoas = carregar_dados()
    pessoa = {"id": len(pessoas) + 1, "nome": nome, "idade": idade, "cpf": cpf}
    pessoas.append(pessoa)
    salvar_dados(pessoas)
    print("Pessoa cadastrada com sucesso!")

def listar_pessoas():
    pessoas = carregar_dados()
    if not pessoas:
        print("Nenhuma pessoa cadastrada.")
        return
    
    for pessoa in pessoas:
        print(f"ID: {pessoa['id']} | Nome: {pessoa['nome']} | Idade: {pessoa['idade']} | CPF: {pessoa['cpf']}")

def atualizar_pessoa():
    listar_pessoas()
    id_pessoa = int(input("ID da pessoa para atualizar: "))
    
    pessoas = carregar_dados()
    for pessoa in pessoas:
        if pessoa['id'] == id_pessoa:
            pessoa['nome'] = input(f"Nome ({pessoa['nome']}): ") or pessoa['nome']
            pessoa['idade'] = int(input(f"Idade ({pessoa['idade']}): ") or pessoa['idade'])
            pessoa['cpf'] = input(f"CPF ({pessoa['cpf']}): ") or pessoa['cpf']
            salvar_dados(pessoas)
            print("Pessoa atualizada com sucesso!")
            return
    print("Pessoa não encontrada.")

def deletar_pessoa():
    listar_pessoas()
    id_pessoa = int(input("ID da pessoa para deletar: "))
    
    pessoas = carregar_dados()
    pessoas = [p for p in pessoas if p['id'] != id_pessoa]
    salvar_dados(pessoas)
    print("Pessoa deletada com sucesso!")

def menu():
    while True:
        print("\n=== CRUD Pessoas ===")
        print("1. Criar pessoa")
        print("2. Listar pessoas")
        print("3. Atualizar pessoa")
        print("4. Deletar pessoa")
        print("5. Sair")
        
        opcao = input("Escolha uma opção: ")
        
        if opcao == '1':
            criar_pessoa()
        elif opcao == '2':
            listar_pessoas()
        elif opcao == '3':
            atualizar_pessoa()
        elif opcao == '4':
            deletar_pessoa()
        elif opcao == '5':
            break
        else:
            print("Opção inválida!")

if __name__ == "__main__":
    menu()

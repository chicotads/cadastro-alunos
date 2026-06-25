# ============================================
# Sistema de Cadastro de Alunos
# Autor: Francisco Carlos Silva Santos
# GitHub: github.com/chicotads
# ============================================

import os
from datetime import datetime

# Banco de dados em memória (lista de dicionários)
alunos = []

def limpar_tela():
    """Limpa o terminal."""
    os.system('cls' if os.name == 'nt' else 'clear')

def pausar():
    """Pausa até o usuário pressionar Enter."""
    input("\nPressione Enter para continuar...")

def exibir_menu():
    """Exibe o menu principal."""
    print("=" * 45)
    print("      SISTEMA DE CADASTRO DE ALUNOS")
    print("=" * 45)
    print("  1. Cadastrar novo aluno")
    print("  2. Listar todos os alunos")
    print("  3. Buscar aluno por nome")
    print("  4. Atualizar nota do aluno")
    print("  5. Remover aluno")
    print("  6. Relatório da turma")
    print("  0. Sair")
    print("=" * 45)

def cadastrar_aluno():
    """Cadastra um novo aluno."""
    print("\n📋 CADASTRAR NOVO ALUNO")
    print("-" * 35)

    nome = input("Nome do aluno: ").strip().title()
    if not nome:
        print("⚠️  Nome não pode ser vazio.")
        return

    turma = input("Turma (ex: Informática Básica, Redes): ").strip()
    if not turma:
        print("⚠️  Turma não pode ser vazia.")
        return

    idade = input("Idade: ").strip()
    if not idade.isdigit() or not (15 <= int(idade) <= 99):
        print("⚠️  Idade inválida. Deve ser entre 15 e 99 anos.")
        return

    try:
        nota = float(input("Nota final (0 a 10): ").replace(",", "."))
        if not (0 <= nota <= 10):
            print("⚠️  Nota deve ser entre 0 e 10.")
            return
    except ValueError:
        print("⚠️  Nota inválida.")
        return

    situacao = "Aprovado ✅" if nota >= 6.0 else "Reprovado ❌"

    aluno = {
        "id": len(alunos) + 1,
        "nome": nome,
        "turma": turma,
        "idade": int(idade),
        "nota": round(nota, 1),
        "situacao": situacao,
        "data_cadastro": datetime.now().strftime("%d/%m/%Y")
    }

    alunos.append(aluno)
    print(f"\n✅ Aluno '{nome}' cadastrado com sucesso!")

def listar_alunos():
    """Lista todos os alunos cadastrados."""
    print("\n📋 LISTA DE ALUNOS")
    print("-" * 70)

    if not alunos:
        print("  Nenhum aluno cadastrado ainda.")
        return

    print(f"{'ID':<5} {'Nome':<25} {'Turma':<20} {'Nota':<8} {'Situação'}")
    print("-" * 70)
    for aluno in alunos:
        print(f"{aluno['id']:<5} {aluno['nome']:<25} {aluno['turma']:<20} {aluno['nota']:<8} {aluno['situacao']}")
    print("-" * 70)
    print(f"  Total de alunos: {len(alunos)}")

def buscar_aluno():
    """Busca um aluno pelo nome."""
    print("\n🔍 BUSCAR ALUNO")
    print("-" * 35)

    termo = input("Digite o nome ou parte do nome: ").strip().lower()
    encontrados = [a for a in alunos if termo in a["nome"].lower()]

    if not encontrados:
        print("⚠️  Nenhum aluno encontrado.")
        return

    print(f"\n{len(encontrados)} aluno(s) encontrado(s):\n")
    for aluno in encontrados:
        print(f"  ID:       {aluno['id']}")
        print(f"  Nome:     {aluno['nome']}")
        print(f"  Turma:    {aluno['turma']}")
        print(f"  Idade:    {aluno['idade']} anos")
        print(f"  Nota:     {aluno['nota']}")
        print(f"  Situação: {aluno['situacao']}")
        print(f"  Cadastro: {aluno['data_cadastro']}")
        print("-" * 35)

def atualizar_nota():
    """Atualiza a nota de um aluno."""
    print("\n✏️  ATUALIZAR NOTA")
    print("-" * 35)

    listar_alunos()
    if not alunos:
        return

    try:
        id_aluno = int(input("\nDigite o ID do aluno: "))
        aluno = next((a for a in alunos if a["id"] == id_aluno), None)

        if not aluno:
            print("⚠️  Aluno não encontrado.")
            return

        nova_nota = float(input(f"Nova nota para {aluno['nome']} (atual: {aluno['nota']}): ").replace(",", "."))
        if not (0 <= nova_nota <= 10):
            print("⚠️  Nota deve ser entre 0 e 10.")
            return

        aluno["nota"] = round(nova_nota, 1)
        aluno["situacao"] = "Aprovado ✅" if nova_nota >= 6.0 else "Reprovado ❌"
        print(f"\n✅ Nota de '{aluno['nome']}' atualizada para {aluno['nota']}!")

    except ValueError:
        print("⚠️  Entrada inválida.")

def remover_aluno():
    """Remove um aluno do sistema."""
    print("\n🗑️  REMOVER ALUNO")
    print("-" * 35)

    listar_alunos()
    if not alunos:
        return

    try:
        id_aluno = int(input("\nDigite o ID do aluno a remover: "))
        aluno = next((a for a in alunos if a["id"] == id_aluno), None)

        if not aluno:
            print("⚠️  Aluno não encontrado.")
            return

        confirmacao = input(f"Confirma a remoção de '{aluno['nome']}'? (s/n): ").lower()
        if confirmacao == "s":
            alunos.remove(aluno)
            print(f"\n✅ Aluno '{aluno['nome']}' removido com sucesso!")
        else:
            print("Operação cancelada.")

    except ValueError:
        print("⚠️  Entrada inválida.")

def relatorio_turma():
    """Exibe um relatório geral da turma."""
    print("\n📊 RELATÓRIO DA TURMA")
    print("-" * 35)

    if not alunos:
        print("  Nenhum aluno cadastrado ainda.")
        return

    total = len(alunos)
    aprovados = sum(1 for a in alunos if "Aprovado" in a["situacao"])
    reprovados = total - aprovados
    media = sum(a["nota"] for a in alunos) / total
    maior_nota = max(alunos, key=lambda a: a["nota"])
    menor_nota = min(alunos, key=lambda a: a["nota"])

    print(f"  Total de alunos:   {total}")
    print(f"  Aprovados:         {aprovados} ({(aprovados/total)*100:.1f}%)")
    print(f"  Reprovados:        {reprovados} ({(reprovados/total)*100:.1f}%)")
    print(f"  Média da turma:    {media:.1f}")
    print(f"  Maior nota:        {maior_nota['nota']} — {maior_nota['nome']}")
    print(f"  Menor nota:        {menor_nota['nota']} — {menor_nota['nome']}")

    # Turmas cadastradas
    turmas = set(a["turma"] for a in alunos)
    print(f"\n  Turmas cadastradas:")
    for turma in turmas:
        total_turma = sum(1 for a in alunos if a["turma"] == turma)
        print(f"    • {turma}: {total_turma} aluno(s)")

def main():
    while True:
        limpar_tela()
        exibir_menu()

        opcao = input("\nEscolha uma opção: ").strip()

        if opcao == "1":
            cadastrar_aluno()
            pausar()
        elif opcao == "2":
            listar_alunos()
            pausar()
        elif opcao == "3":
            buscar_aluno()
            pausar()
        elif opcao == "4":
            atualizar_nota()
            pausar()
        elif opcao == "5":
            remover_aluno()
            pausar()
        elif opcao == "6":
            relatorio_turma()
            pausar()
        elif opcao == "0":
            print("\nSistema encerrado. Até logo!")
            print("github.com/chicotads")
            break
        else:
            print("⚠️  Opção inválida. Tente novamente.")
            pausar()

if __name__ == "__main__":
    main()

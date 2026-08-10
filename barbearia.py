"""
Sistema de Agendamento de Barbearia
------------------------------------
Projeto em Python que permite:
  - Cadastrar clientes com horário agendado e barbeiro responsável
  - Listar todos os agendamentos
  - Remover um agendamento (ex: cliente não compareceu / cancelamento)
  - Persistir os dados em um arquivo JSON, para não perder as
    informações ao fechar o programa

Conceitos usados: Programação Orientada a Objetos, tratamento de
exceções, manipulação de arquivos (JSON), datetime, e um menu
interativo via terminal.
"""

import json
import os
from datetime import datetime
from dataclasses import dataclass, asdict, field
import uuid

ARQUIVO_DADOS = "agendamentos.json"
FORMATO_DATA = "%d/%m/%Y %H:%M"


@dataclass
class Agendamento:
    """Representa um agendamento de corte de cabelo."""
    cliente: str
    barbeiro: str
    horario: str          # string no formato dd/mm/aaaa HH:MM
    servico: str = "Corte de cabelo"
    id: str = field(default_factory=lambda: str(uuid.uuid4())[:8])

    def __str__(self):
        return (f"[{self.id}] Cliente: {self.cliente:<20} "
                f"Barbeiro: {self.barbeiro:<15} "
                f"Serviço: {self.servico:<18} "
                f"Horário: {self.horario}")


class SistemaBarbearia:
    """Gerencia a lista de agendamentos: adicionar, remover, listar e persistir."""

    def __init__(self, arquivo=ARQUIVO_DADOS):
        self.arquivo = arquivo
        self.agendamentos = []
        self.carregar_dados()

    # ---------- Persistência ----------
    def carregar_dados(self):
        if os.path.exists(self.arquivo):
            try:
                with open(self.arquivo, "r", encoding="utf-8") as f:
                    dados = json.load(f)
                    self.agendamentos = [Agendamento(**item) for item in dados]
            except (json.JSONDecodeError, TypeError):
                print("Aviso: arquivo de dados corrompido. Iniciando lista vazia.")
                self.agendamentos = []

    def salvar_dados(self):
        with open(self.arquivo, "w", encoding="utf-8") as f:
            json.dump([asdict(a) for a in self.agendamentos], f, indent=4, ensure_ascii=False)

    # ---------- Regras de negócio ----------
    def validar_horario(self, horario_str):
        try:
            return datetime.strptime(horario_str, FORMATO_DATA)
        except ValueError:
            raise ValueError("Formato de horário inválido. Use dd/mm/aaaa HH:MM (ex: 25/12/2026 14:30)")

    def horario_conflitante(self, barbeiro, horario_str):
        """Verifica se o barbeiro já tem alguém marcado nesse mesmo horário."""
        for ag in self.agendamentos:
            if ag.barbeiro.lower() == barbeiro.lower() and ag.horario == horario_str:
                return True
        return False

    def adicionar_agendamento(self, cliente, barbeiro, horario_str, servico="Corte de cabelo"):
        self.validar_horario(horario_str)  # lança ValueError se inválido

        if self.horario_conflitante(barbeiro, horario_str):
            raise ValueError(f"O barbeiro {barbeiro} já possui um agendamento nesse horário.")

        novo = Agendamento(cliente=cliente, barbeiro=barbeiro, horario=horario_str, servico=servico)
        self.agendamentos.append(novo)
        self.salvar_dados()
        return novo

    def remover_agendamento(self, id_agendamento):
        for ag in self.agendamentos:
            if ag.id == id_agendamento:
                self.agendamentos.remove(ag)
                self.salvar_dados()
                return ag
        return None

    def listar_agendamentos(self):
        # Ordena por data/hora
        return sorted(self.agendamentos, key=lambda a: self.validar_horario(a.horario))


# ------------------- Interface de linha de comando -------------------

def limpar_tela():
    os.system("cls" if os.name == "nt" else "clear")


def menu():
    print("=" * 55)
    print("        SISTEMA DE AGENDAMENTO - BARBEARIA")
    print("=" * 55)
    print("1. Adicionar agendamento")
    print("2. Listar agendamentos")
    print("3. Remover agendamento (cancelamento / não comparecimento)")
    print("4. Sair")
    print("-" * 55)


def main():
    sistema = SistemaBarbearia()

    while True:
        menu()
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            print("\n--- Novo agendamento ---")
            cliente = input("Nome do cliente: ").strip()
            barbeiro = input("Nome do barbeiro: ").strip()
            servico = input("Serviço (Enter para 'Corte de cabelo'): ").strip() or "Corte de cabelo"
            horario = input("Horário (dd/mm/aaaa HH:MM): ").strip()

            try:
                novo = sistema.adicionar_agendamento(cliente, barbeiro, horario, servico)
                print(f"\n✔ Agendamento criado com sucesso! ID: {novo.id}")
            except ValueError as e:
                print(f"\n✘ Erro: {e}")

            input("\nPressione Enter para continuar...")

        elif opcao == "2":
            print("\n--- Agendamentos ---")
            lista = sistema.listar_agendamentos()
            if not lista:
                print("Nenhum agendamento cadastrado.")
            else:
                for ag in lista:
                    print(ag)
            input("\nPressione Enter para continuar...")

        elif opcao == "3":
            print("\n--- Remover agendamento ---")
            lista = sistema.listar_agendamentos()
            if not lista:
                print("Nenhum agendamento cadastrado.")
            else:
                for ag in lista:
                    print(ag)
                id_remover = input("\nDigite o ID do agendamento a remover: ").strip()
                removido = sistema.remover_agendamento(id_remover)
                if removido:
                    print(f"\n✔ Agendamento de '{removido.cliente}' removido com sucesso.")
                else:
                    print("\n✘ ID não encontrado.")
            input("\nPressione Enter para continuar...")

        elif opcao == "4":
            print("\nEncerrando o sistema. Até logo!")
            break

        else:
            print("\nOpção inválida, tente novamente.")
            input("Pressione Enter para continuar...")

        limpar_tela()


if __name__ == "__main__":
    main()

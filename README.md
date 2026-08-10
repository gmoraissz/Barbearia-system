# Barbearia system
Sistema de agendamento simples

# 💈 Sistema de Agendamento - Barbearia

Sistema simples em Python para gerenciar agendamentos de uma barbearia via terminal. Permite cadastrar clientes com horário e barbeiro, listar os agendamentos e removê-los (por exemplo, em caso de não comparecimento ou cancelamento).

## ✨ Funcionalidades

- ✅ Cadastrar agendamento (cliente, barbeiro, serviço e horário)
- 📋 Listar todos os agendamentos ordenados por data/hora
- ❌ Remover agendamento (cancelamento / no-show)
- 💾 Persistência automática em arquivo JSON (os dados não se perdem ao fechar o programa)
- 🔒 Validação de horário e checagem de conflito de agenda por barbeiro

## 🛠️ Tecnologias

- Python 3.8+
- Apenas bibliotecas padrão (`json`, `datetime`, `dataclasses`, `uuid`, `os`) — **sem dependências externas**

## 📦 Estrutura do projeto

```
barbearia-sistema/
├── barbearia.py         # Código principal do sistema
├── README.md             # Este arquivo
├── LICENSE                # Licença MIT
├── .gitignore             # Arquivos ignorados pelo Git
└── requirements.txt       # Dependências (nenhuma externa)
```

## 🚀 Como executar

1. Clone o repositório:
   ```bash
   git clone https://github.com/gmoraissz/Barbearia-system/tree/main
   cd barbearia-sistema
   ```

2. Execute o programa:
   ```bash
   python3 barbearia.py
   ```

3. Use o menu interativo no terminal para adicionar, listar e remover agendamentos.

## 📝 Exemplo de uso

```
=======================================================
        SISTEMA DE AGENDAMENTO - BARBEARIA
=======================================================
1. Adicionar agendamento
2. Listar agendamentos
3. Remover agendamento (cancelamento / não comparecimento)
4. Sair
-------------------------------------------------------
Escolha uma opção: 1

--- Novo agendamento ---
Nome do cliente: João Silva
Nome do barbeiro: Carlos
Serviço (Enter para 'Corte de cabelo'):
Horário (dd/mm/aaaa HH:MM): 15/08/2026 10:00

✔ Agendamento criado com sucesso! ID: a1b2c3d4
```

## 🗺️ Possíveis melhorias futuras

- [ ] Interface gráfica (Tkinter) ou web (Flask/Django)
- [ ] Cadastro de múltiplos serviços com preços
- [ ] Histórico de clientes atendidos
- [ ] Notificação/lembrete de horário

## 📄 Licença

Este projeto está sob a licença MIT — veja o arquivo [LICENSE](LICENSE) para mais detalhes.
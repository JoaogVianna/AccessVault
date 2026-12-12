# Cofre de Login

Tela de login em estilo cofre que mostra quem foi a última pessoa a entrar.

Feito com Python, Tkinter e SQLite.

## Funcionalidades

- Cadastro e login de agentes
- Senhas salvas como hash com salt (PBKDF2)
- Bloqueio de 30 segundos após 3 tentativas erradas
- Último acesso e histórico dos 5 mais recentes, com data e hora

## Como rodar

No Linux, se faltar o Tkinter:

```bash
sudo apt install python3-tk
```

Depois, dentro da pasta do projeto:

```bash
python3 main.py
```

## Arquivos

| Arquivo | Função |
|---|---|
| `main.py` | Inicia o programa |
| `banco.py` | Banco de dados, senhas e acessos |
| `tela.py` | Interface gráfica |
| `usuarios.db` | Banco, criado na primeira execução |

## Limitações

Projeto de estudo. O banco fica em um arquivo local sem proteção e o bloqueio zera ao fechar o programa.

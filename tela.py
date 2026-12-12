import math
import time
import tkinter as tk

import banco

ACO = "#1b1d21"
PAINEL = "#2b2f36"
METAL = "#8a919c"
OURO = "#d4a937"
VERDE = "#4cd964"
VERMELHO = "#ff5c5c"

MAX_TENTATIVAS = 3
ESPERA = 30  # segundos de bloqueio
erros = 0
bloqueado_ate = 0


def texto(janela, conteudo, tamanho=11, cor=METAL):
    item = tk.Label(janela, text=conteudo, bg=ACO, fg=cor, font=("Courier", tamanho, "bold"))
    item.pack(pady=3)
    return item


def campo(janela, titulo, esconder=""):
    texto(janela, titulo)
    entrada = tk.Entry(janela, show=esconder, justify="center", width=20, bg=PAINEL, fg=VERDE,
                       insertbackground=VERDE, relief="flat", font=("Courier", 14),
                       highlightthickness=2, highlightbackground=METAL, highlightcolor=OURO)
    entrada.pack(ipady=4)
    return entrada


def botao(janela, conteudo, comando):
    tk.Button(janela, text=conteudo, command=comando, width=20, bg=OURO, fg=ACO,
              activebackground="#f0c850", relief="raised", bd=3,
              font=("Courier", 12, "bold")).pack(pady=5)


def desenhar_cofre(janela, cor):
    tela = tk.Canvas(janela, width=150, height=150, bg=ACO, highlightthickness=0)
    tela.pack(pady=(15, 5))
    tela.create_oval(5, 5, 145, 145, fill=PAINEL, outline=METAL, width=6)
    for i in range(24):  # marcas do disco
        a = math.radians(i * 15)
        tela.create_line(75 + 52 * math.cos(a), 75 + 52 * math.sin(a),
                         75 + 61 * math.cos(a), 75 + 61 * math.sin(a), fill=METAL, width=2)
    for i in range(3):  # volante
        a = math.radians(i * 60 + 30)
        dx, dy = 40 * math.cos(a), 40 * math.sin(a)
        tela.create_line(75 - dx, 75 - dy, 75 + dx, 75 + dy, fill=cor, width=7, capstyle="round")
    tela.create_oval(57, 57, 93, 93, fill=cor, outline=ACO, width=3)


def limpar(janela):
    janela.unbind("<Return>")
    for item in janela.winfo_children():
        item.destroy()


def tela_login(janela):
    limpar(janela)
    desenhar_cofre(janela, OURO)
    texto(janela, "COFRE TRANCADO", 18, OURO)
    nome = campo(janela, "AGENTE")
    senha = campo(janela, "CÓDIGO SECRETO", "●")
    aviso = texto(janela, "")
    nome.focus()

    mostrar = tk.BooleanVar()
    tk.Checkbutton(janela, text="mostrar código", variable=mostrar, bg=ACO, fg=METAL,
                   selectcolor=PAINEL, activebackground=ACO, highlightthickness=0,
                   font=("Courier", 10),
                   command=lambda: senha.config(show="" if mostrar.get() else "●")).pack()

    def clicar_cadastrar():
        usuario = nome.get().strip()
        if not usuario or not senha.get():
            aviso.config(text="Preencha os dois campos", fg=VERMELHO)
        elif len(senha.get()) < 6:
            aviso.config(text="Código: mínimo 6 caracteres", fg=VERMELHO)
        elif banco.cadastrar(usuario, senha.get()):
            aviso.config(text="Agente cadastrado!", fg=VERDE)
        else:
            aviso.config(text="Esse agente já existe", fg=VERMELHO)

    def clicar_entrar():
        global erros, bloqueado_ate
        falta = int(bloqueado_ate - time.time()) + 1
        if time.time() < bloqueado_ate:
            aviso.config(text=f"Cofre bloqueado: {falta}s", fg=VERMELHO)
            return
        usuario = nome.get().strip()
        if not banco.entrar(usuario, senha.get()):
            senha.delete(0, tk.END)
            erros += 1
            if erros >= MAX_TENTATIVAS:
                erros = 0
                bloqueado_ate = time.time() + ESPERA
                aviso.config(text=f"🔒 BLOQUEADO POR {ESPERA}s", fg=VERMELHO)
            else:
                aviso.config(text=f"ACESSO NEGADO ({MAX_TENTATIVAS - erros} restantes)", fg=VERMELHO)
            return
        erros = 0
        ultimo = banco.ultimo_acesso()  # busca antes de registrar
        banco.registrar_acesso(usuario)
        tela_inicial(janela, usuario, ultimo)

    botao(janela, "ABRIR COFRE", clicar_entrar)
    botao(janela, "NOVO AGENTE", clicar_cadastrar)
    janela.bind("<Return>", lambda evento: clicar_entrar())


def tela_inicial(janela, usuario, ultimo):
    limpar(janela)
    desenhar_cofre(janela, VERDE)
    texto(janela, "ACESSO LIBERADO", 18, VERDE)
    texto(janela, f"Bem-vindo, agente {usuario}", 12)
    texto(janela, "── ÚLTIMO A ENTRAR ──", 11, OURO)
    if ultimo:
        quem, quando = ultimo
        texto(janela, quem, 16, VERDE)
        texto(janela, quando or "horário não registrado")
    else:
        texto(janela, "Você é o primeiro!", 13, VERDE)
    texto(janela, "── HISTÓRICO ──", 11, OURO)
    for quem, quando in banco.historico():
        texto(janela, f"{quem} · {quando or 'sem horário'}", 9)
    botao(janela, "TRANCAR", lambda: tela_login(janela))


def abrir():
    janela = tk.Tk()
    janela.title("Cofre")
    janela.geometry("360x580")
    janela.configure(bg=ACO)
    tela_login(janela)
    janela.mainloop()

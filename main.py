import tkinter as tk

# Senhas alteradas para string para bater com o retorno de .get()
contas = [
    ("Lan", "123"),
    ("Rafael", "98912032")
]

janela = tk.Tk()
janela.title("GameCatalog")
janela.geometry("400x300")

# Frame principal
pagina_login = tk.Frame(janela)
pagina_login.pack(pady=20)  # .pack() adicionado para exibir o Frame

# Elementos colocados dentro de pagina_login
tk.Label(pagina_login, text="Usuário").pack()
usuario_entry = tk.Entry(pagina_login)
usuario_entry.pack()

tk.Label(pagina_login, text="Senha").pack()
senha_entry = tk.Entry(pagina_login, show="*")  # show="*" esconde os caracteres da senha
senha_entry.pack()


def login():
    usuario = usuario_entry.get()
    senha = senha_entry.get()

    if (usuario, senha) in contas:
        mensagem_label['text'] = "Logado com sucesso"
        mensagem_label['fg'] = "green"
    else:
        mensagem_label['text'] = "Usuário ou senha incorreto"
        mensagem_label['fg'] = "red"


tk.Button(pagina_login, text="Entrar", command=login).pack(pady=10)

mensagem_label = tk.Label(pagina_login, text="")
mensagem_label.pack()

janela.mainloop()
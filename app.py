import tkinter as tk
from tkinter import ttk
import sqlite3


# ---------------- BANCO ----------------

conn = sqlite3.connect("banco.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS produtos(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT,
    preco REAL
)
""")

conn.commit()
conn.close()


# ---------------- FUNÇÕES ----------------

def inserir():

    nome = entry_nome.get()
    preco = entry_preco.get()

    conn = sqlite3.connect("banco.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO produtos(nome,preco) VALUES (?,?)",
        (nome, preco)
    )

    conn.commit()
    conn.close()

    listar()


def listar():

    for item in tabela.get_children():
        tabela.delete(item)

    conn = sqlite3.connect("banco.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM produtos")
    dados = cursor.fetchall()

    for linha in dados:
        tabela.insert("", "end", values=linha)

    conn.close()


def excluir():

    item = tabela.selection()[0]
    dados = tabela.item(item, "values")

    conn = sqlite3.connect("banco.db")
    cursor = conn.cursor()

    cursor.execute("DELETE FROM produtos WHERE id=?", (dados[0],))

    conn.commit()
    conn.close()

    listar()


# ---------------- JANELA ----------------

janela = tk.Tk()
janela.title("Sistema CRUD")
janela.geometry("700x400")


# -------- FRAME CAMPOS --------

frame_campos = tk.Frame(janela)
frame_campos.pack(pady=10)

tk.Label(frame_campos, text="Nome").grid(row=0, column=0)

entry_nome = tk.Entry(frame_campos)
entry_nome.grid(row=0, column=1)

tk.Label(frame_campos, text="Preço").grid(row=1, column=0)

entry_preco = tk.Entry(frame_campos)
entry_preco.grid(row=1, column=1)


# -------- FRAME BOTÕES --------

frame_botoes = tk.Frame(janela)
frame_botoes.pack(pady=10)

btn_inserir = tk.Button(frame_botoes, text="Inserir", command=inserir)
btn_inserir.grid(row=0, column=0, padx=10)

btn_excluir = tk.Button(frame_botoes, text="Excluir", command=excluir)
btn_excluir.grid(row=0, column=1, padx=10)


# -------- TABELA --------

frame_tabela = tk.Frame(janela)
frame_tabela.pack(fill="both", expand=True)

tabela = ttk.Treeview(frame_tabela, columns=("id","nome","preco"), show="headings")

tabela.heading("id", text="ID")
tabela.heading("nome", text="Nome")
tabela.heading("preco", text="Preço")

tabela.pack(fill="both", expand=True)


listar()

janela.mainloop()
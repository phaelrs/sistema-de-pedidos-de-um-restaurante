import tkinter as tk
from tkinter import messagebox, simpledialog
from tkinter import ttk

# -------------------------
#      DADOS DO SISTEMA
# -------------------------

cardapio = {
    1: {"nome": "Hambúrguer", "preco": 18.50},
    2: {"nome": "Batata Frita", "preco": 12.00},
    3: {"nome": "Refrigerante", "preco": 6.00},
    4: {"nome": "Suco Natural", "preco": 8.00},
    5: {"nome": "Café", "preco": 4.00},
}

pedido_atual = []
historico_pedidos = []  


# -------------------------
#      FUNÇÕES LÓGICAS
# -------------------------

def adicionar_item(cod):
    pedido_atual.append(cod)
    atualizar_lista()


def atualizar_lista():
    lista_pedidos.delete(0, tk.END)
    total = 0
    for cod in pedido_atual:
        item = cardapio[cod]
        lista_pedidos.insert(tk.END, f"{item['nome']} - R${item['preco']:.2f}")
        total += item["preco"]
    label_total.config(text=f"Total: R${total:.2f}")


def concluir_pedido():
    if not pedido_atual:
        messagebox.showinfo("Aviso", "Nenhum pedido para concluir!")
        return

    nome = simpledialog.askstring("Nome do Cliente", "Digite o nome do cliente:")
    if not nome or not nome.strip():
        messagebox.showinfo("Aviso", "Informe um nome válido!")
        return

    pedido = {
        "cliente": nome.strip(),
        "itens": pedido_atual.copy(),
        "total": sum(cardapio[c]["preco"] for c in pedido_atual)
    }

    historico_pedidos.append(pedido)
    messagebox.showinfo("Pedido Concluído", f"Pedido de {pedido['cliente']} concluído com sucesso!")
    pedido_atual.clear()
    atualizar_lista()
    atualizar_historico()

def fechar_conta():
    if not pedido_atual:
        messagebox.showinfo("Aviso", "Nenhum pedido para fechar!")
        return

    total = sum(cardapio[cod]["preco"] for cod in pedido_atual)
    messagebox.showinfo("Conta Final", f"Total a pagar: R${total:.2f}")


def atualizar_historico():
    # limpa treeview
    for row in tree.get_children():
        tree.delete(row)
    # insere todos os pedidos do histórico
    for idx, p in enumerate(historico_pedidos, start=1):
        tree.insert("", "end", iid=str(idx-1), values=(p["cliente"], f"R${p['total']:.2f}"))


def mostrar_detalhes_event(event):
    # quando um item do histórico é selecionado, mostrar os detalhes abaixo
    sel = tree.focus()
    detalhes_list.delete(0, tk.END)
    if not sel:
        return
    idx = int(sel)
    pedido = historico_pedidos[idx]
    detalhes_list.insert(tk.END, f"Cliente: {pedido['cliente']}")
    detalhes_list.insert(tk.END, f"Total: R${pedido['total']:.2f}")
    detalhes_list.insert(tk.END, "Itens:")
    for cod in pedido["itens"]:
        detalhes_list.insert(tk.END, f"  - {cardapio[cod]['nome']} (R${cardapio[cod]['preco']:.2f})")



#      INTERFACE 


janela = tk.Tk()
janela.title("Sistema de Restaurante")
janela.geometry("750x500")
janela.resizable(False, False)

# Notebook (abas)
notebook = ttk.Notebook(janela)
notebook.pack(fill="both", expand=True, padx=10, pady=10)

# ----- Aba 1: Atendimento / Pedido Atual -----
frame_atendimento = ttk.Frame(notebook)
notebook.add(frame_atendimento, text="Atendimento")

# Cardápio (botões)
frame_botoes = ttk.Frame(frame_atendimento)
frame_botoes.pack(side="left", fill="y", padx=10, pady=10)

ttk.Label(frame_botoes, text="Cardápio", font=("Arial", 14, "bold")).pack(pady=5)
for cod, item in cardapio.items():
    btn = ttk.Button(
        frame_botoes,
        text=f"{item['nome']} (R${item['preco']:.2f})",
        command=lambda c=cod: adicionar_item(c),
        width=30
    )
    btn.pack(pady=3)

# Pedido atual (direita)
frame_pedido = ttk.Frame(frame_atendimento)
frame_pedido.pack(side="left", fill="both", expand=True, padx=10, pady=10)

ttk.Label(frame_pedido, text="Pedido Atual", font=("Arial", 14, "bold")).pack(pady=5)
lista_pedidos = tk.Listbox(frame_pedido, width=50, height=12)
lista_pedidos.pack()

label_total = ttk.Label(frame_pedido, text="Total: R$0.00", font=("Arial", 12, "bold"))
label_total.pack(pady=8)

btn_frame = ttk.Frame(frame_pedido)
btn_frame.pack(pady=5)

btn_concluir = ttk.Button(btn_frame, text="Concluir Pedido", command=concluir_pedido)
btn_concluir.grid(row=0, column=0, padx=5)

btn_fechar = ttk.Button(btn_frame, text="Fechar Conta", command=fechar_conta)
btn_fechar.grid(row=0, column=1, padx=5)

# ----- Aba 2: Histórico de Pedidos -----
frame_historico = ttk.Frame(notebook)
notebook.add(frame_historico, text="Histórico")

ttk.Label(frame_historico, text="Histórico de Pedidos Concluídos", font=("Arial", 14, "bold")).pack(pady=8)

# Treeview com colunas Cliente e Total
cols = ("cliente", "total")
tree = ttk.Treeview(frame_historico, columns=cols, show="headings", height=12)
tree.heading("cliente", text="Cliente")
tree.heading("total", text="Total")
tree.column("cliente", width=300)
tree.column("total", width=100, anchor="center")
tree.pack(padx=10, pady=5)

# Bind para mostrar detalhes ao selecionar
tree.bind("<<TreeviewSelect>>", mostrar_detalhes_event)

# Caixa de detalhes abaixo
ttk.Label(frame_historico, text="Detalhes do Pedido:", font=("Arial", 12, "bold")).pack(pady=6)
detalhes_list = tk.Listbox(frame_historico, width=60, height=8)
detalhes_list.pack(padx=10, pady=5)

# Botão para atualizar/recarregar histórico manualmente (opcional)
btn_refresh = ttk.Button(frame_historico, text="Atualizar Histórico", command=atualizar_historico)
btn_refresh.pack(pady=6)

# Inicializa histórico vazio
atualizar_historico()

# Inicia a interface
janela.mainloop()
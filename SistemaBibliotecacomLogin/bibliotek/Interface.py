import tkinter as tk
from tkinter import ttk, messagebox
from CRUD import LivroCRUD

class BibliotecaApp:
    # A interface precisa iniciars com os Controllers
    # ele não  funciona como no java, POO em pýthon é mais "compacto"
    # aqui os tratamentos foram feitos com if
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema de Biblioteca")
        self.root.iconbitmap("C:/Users/muril/OneDrive/Área de Trabalho/BibliotecaLogo.ico")
        self.root.geometry("800x500")
        self.crud = LivroCRUD()

        # ===== Campos de entrada de dados =====
        tk.Label(root, text="Nome do Livro:").grid(row=0, column=0, padx=5, pady=5)
        self.nome_entry = tk.Entry(root, width=70)
        self.nome_entry.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(root, text="Autor:").grid(row=1, column=0, padx=5, pady=5)
        self.autor_entry = tk.Entry(root, width=40)
        self.autor_entry.grid(row=1, column=1, padx=5, pady=5)

        tk.Label(root, text="Páginas:").grid(row=2, column=0, padx=5, pady=5)
        self.paginas_entry = tk.Entry(root, width=40)
        self.paginas_entry.grid(row=2, column=1, padx=5, pady=5)

        tk.Label(root, text="Data de Publicação (01/01/1999):").grid(row=3, column=0, padx=5, pady=5)
        self.data_entry = tk.Entry(root, width=40,)
        self.data_entry.grid(row=3, column=1, padx=5, pady=5)

        # ===== Botões para manipulação e pesquisa =====
        tk.Button(root, text="Inserir", width=20, command=self.inserir, bg="blue", fg="white").grid(row=4, column=0, pady=10)
        tk.Button(root, text="Listar", width=20, command=self.listar).grid(row=4, column=1,pady=10)
        tk.Button(root, text="Atualizar", width=10, command=self.atualizar, bg="yellow").grid(row=4, column=2, padx=2,pady=10)
        tk.Button(root, text="Deletar", width=10, command=self.deletar, bg="red").grid(row=4, column=3, padx=2, pady=10)

        # ===== Tabela =====
        self.tree = ttk.Treeview(root, columns=("ID", "Nome", "Autor", "Paginas", "Data"), show="headings")
        for col in self.tree["columns"]:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=120)
        self.tree.grid(row=5, column=0, columnspan=4, padx=10, pady=10)

    # ===== Controllers =====
    # Obs: é necessário selecionar a lista de dados para conseguir atualizar ou deletar dados

    # Ação do botão de inserir
    def inserir(self):
        nome = self.nome_entry.get()
        autor = self.autor_entry.get()
        paginas = self.paginas_entry.get()
        data_pub = self.data_entry.get()
        # Não pode deixar nenhum campo vazio ao inserir
        if not (nome and autor and paginas and data_pub):
            messagebox.showwarning("Erro", "Preencha todos os campos!")
            return

        self.crud.inserir(nome, autor, paginas, data_pub)
        self.listar()
        messagebox.showinfo("Sucesso", "Livro inserido!")
        self.limpar()

    # Método para pegar os dados e colocar os dados do banco na tabela
    def listar(self):
        #percorre a as colunas da tabela e deleta
        for row in self.tree.get_children():
            self.tree.delete(row)
        #percorre as colunas da tabela e inseri os dados existentes do BD
        for livro in self.crud.listar():
            self.tree.insert("", tk.END, values=livro)

    # Ação do botão atualizar
    def atualizar(self):
        item = self.tree.selection()
        if not item:
            messagebox.showwarning("Erro", "Selecione um livro!")
            return
        valores = self.tree.item(item, "values")
        idlivro = valores[0]

        nome = self.nome_entry.get()
        autor = self.autor_entry.get()
        paginas = self.paginas_entry.get()
        data_pub = self.data_entry.get()

        self.crud.atualizar(idlivro, nome, autor, paginas, data_pub)
        self.listar()
        messagebox.showinfo("Sucesso", "Livro atualizado!")
        self.limpar()

    # Ação do Botão de Deletar
    def deletar(self):
        item = self.tree.selection()
        if not item:
            messagebox.showwarning("Erro", "Selecione um livro!")
            return
        idlivro = self.tree.item(item, "values")[0]
        self.crud.deletar(idlivro)
        self.listar()
        messagebox.showinfo("Sucesso", "Livro deletado!")

    def limpar(self):
        self.nome_entry.delete(0, tk.END)
        self.autor_entry.delete(0, tk.END)
        self.data_entry.delete(0, tk.END)
        self.paginas_entry.delete(0, tk.END)

# ===== Rodar a aplicação =====
if __name__ == "__main__":
    root = tk.Tk()
    app = BibliotecaApp(root)
    root.mainloop()

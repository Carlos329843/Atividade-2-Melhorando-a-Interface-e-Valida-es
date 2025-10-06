import tkinter as tk
from tkinter import ttk, messagebox
from typing import List, Dict, Any
import random

class BookstoreSystem:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title(" Sistema de Livraria - Catálogo Digital Profissional")
        self.root.geometry("900x900")
        self.root.configure(bg='#f0f0f0')
        
        # Lista para armazenar os livros
        self.books: List[Dict[str, Any]] = []
        
        # Gêneros pré-definidos
        self.genres = [
            "Ficção", "Romance", "Fantasia", "Ficção Científica", 
            "Mistério", "Suspense", "Terror", "Aventura",
            "Biografia", "História", "Ciência", "Autoajuda",
            "Infantil", "Juvenil", "Poesia", "Teatro", "Outro"
        ]
        
        # Criar a interface
        self.create_widgets()
        
    def create_widgets(self):
        """Cria todos os widgets da interface organizados em frames"""
        
        #  DESAFIO 1: ORGANIZAÇÃO COM FRAMES PROFISSIONAIS
        main_frame = ttk.Frame(self.root, padding="15")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Frame de informações (topo)
        self.create_info_frame(main_frame)
        
        # Frame de cadastro (lado esquerdo)
        self.create_cadastro_frame(main_frame)
        
        # Frame de busca (lado direito superior)
        self.create_busca_frame(main_frame)
        
        # Frame da lista de livros (lado direito inferior)
        self.create_lista_frame(main_frame)
        
        # Bind de teclado
        self.root.bind('<Return>', lambda event: self.add_book())
        self.root.bind('<Escape>', lambda event: self.limpar_campos())
        
    def create_info_frame(self, parent):
        """Frame de informações gerais"""
        self.frame_info = ttk.LabelFrame(parent, text=" Informações do Sistema", 
                                        padding="10", relief=tk.GROOVE)
        self.frame_info.pack(fill=tk.X, pady=(0, 10))
        
        # Contador de livros
        self.book_count_label = ttk.Label(self.frame_info, 
                                         text="Total de Livros: 0", 
                                         font=('Arial', 11, 'bold'),
                                         foreground='#2E86AB')
        self.book_count_label.pack(side=tk.LEFT, padx=(0, 20))
        
        # Status do sistema
        self.system_status = ttk.Label(self.frame_info, 
                                      text=" Sistema Pronto", 
                                      font=('Arial', 10),
                                      foreground='#28a745')
        self.system_status.pack(side=tk.LEFT, padx=(0, 20))
        
        # Mensagem de feedback
        self.feedback_label = ttk.Label(self.frame_info, 
                                       text="Bem-vindo ao Sistema de Livraria!",
                                       font=('Arial', 9),
                                       foreground='#6c757d')
        self.feedback_label.pack(side=tk.RIGHT)
        
    def create_cadastro_frame(self, parent):
        """Frame de cadastro de livros"""
        self.frame_cadastro = ttk.LabelFrame(parent, text=" Cadastrar Novo Livro", 
                                           padding="15", relief=tk.GROOVE)
        self.frame_cadastro.pack(side=tk.LEFT, fill=tk.BOTH, padx=(0, 10), expand=True)
        
        # Campo Título
        ttk.Label(self.frame_cadastro, text="Título:*", 
                 font=('Arial', 10, 'bold')).grid(row=0, column=0, sticky=tk.W, pady=5)
        self.title_entry = ttk.Entry(self.frame_cadastro, width=30, font=('Arial', 10))
        self.title_entry.grid(row=0, column=1, sticky=tk.W, pady=5, padx=(10, 0))
        self.title_entry.bind('<KeyRelease>', self.validar_campo_titulo)
        
        # Campo Autor
        ttk.Label(self.frame_cadastro, text="Autor:*", 
                 font=('Arial', 10, 'bold')).grid(row=1, column=0, sticky=tk.W, pady=5)
        self.author_entry = ttk.Entry(self.frame_cadastro, width=30, font=('Arial', 10))
        self.author_entry.grid(row=1, column=1, sticky=tk.W, pady=5, padx=(10, 0))
        self.author_entry.bind('<KeyRelease>', self.validar_campo_autor)
        
        #  DESAFIO 4: CAMPO ISBN
        ttk.Label(self.frame_cadastro, text="ISBN:", 
                 font=('Arial', 10, 'bold')).grid(row=2, column=0, sticky=tk.W, pady=5)
        self.isbn_entry = ttk.Entry(self.frame_cadastro, width=30, font=('Arial', 10))
        self.isbn_entry.grid(row=2, column=1, sticky=tk.W, pady=5, padx=(10, 0))
        ttk.Label(self.frame_cadastro, text="Opcional - 10 ou 13 caracteres", 
                 font=('Arial', 8), foreground='gray').grid(row=3, column=1, sticky=tk.W, padx=(10, 0))
        
        # Campo Ano
        ttk.Label(self.frame_cadastro, text="Ano:*", 
                 font=('Arial', 10, 'bold')).grid(row=4, column=0, sticky=tk.W, pady=5)
        self.year_entry = ttk.Entry(self.frame_cadastro, width=30, font=('Arial', 10))
        self.year_entry.grid(row=4, column=1, sticky=tk.W, pady=5, padx=(10, 0))
        
        #  DESAFIO 3: VALIDAÇÃO EM TEMPO REAL PARA ANO
        self.year_entry.bind('<KeyRelease>', self.validar_campo_ano)
        self.year_validation_label = ttk.Label(self.frame_cadastro, text="", font=('Arial', 8))
        self.year_validation_label.grid(row=5, column=1, sticky=tk.W, padx=(10, 0))
        
        # Campo Gênero
        ttk.Label(self.frame_cadastro, text="Gênero:*", 
                 font=('Arial', 10, 'bold')).grid(row=6, column=0, sticky=tk.W, pady=5)
        self.genre_combo = ttk.Combobox(self.frame_cadastro, values=self.genres, 
                                       width=27, state="readonly", font=('Arial', 10))
        self.genre_combo.grid(row=6, column=1, sticky=tk.W, pady=5, padx=(10, 0))
        self.genre_combo.set("")
        
        # Frame de botões de cadastro
        btn_frame = ttk.Frame(self.frame_cadastro)
        btn_frame.grid(row=7, column=0, columnspan=2, pady=15)
        
        # Botão Adicionar Livro
        self.add_button = ttk.Button(btn_frame, text=" Adicionar Livro", 
                                   command=self.add_book, style='Accent.TButton')
        self.add_button.pack(side=tk.LEFT, padx=(0, 10))
        
        #  DESAFIO 5: BOTÃO LIMPAR CAMPOS
        self.clear_button = ttk.Button(btn_frame, text=" Limpar Campos", 
                                     command=self.limpar_campos)
        self.clear_button.pack(side=tk.LEFT, padx=(0, 10))
        
        #  DESAFIO EXTRA: BOTÃO GERAR ISBN FAKE
        self.fake_isbn_button = ttk.Button(btn_frame, text=" Gerar ISBN Fake", 
                                         command=self.gerar_isbn_fake)
        self.fake_isbn_button.pack(side=tk.LEFT)
        
    def create_busca_frame(self, parent):
        """Frame de busca e filtros"""
        self.frame_busca = ttk.LabelFrame(parent, text=" Buscar e Filtrar Livros", 
                                        padding="15", relief=tk.GROOVE)
        self.frame_busca.pack(fill=tk.X, pady=(0, 10))
        
        # Linha 1: Busca
        ttk.Label(self.frame_busca, text="Pesquisar:", 
                 font=('Arial', 10, 'bold')).grid(row=0, column=0, sticky=tk.W, padx=(0, 5))
        self.search_entry = ttk.Entry(self.frame_busca, width=25, font=('Arial', 10))
        self.search_entry.grid(row=0, column=1, sticky=tk.W, padx=(0, 10))
        
        self.search_button = ttk.Button(self.frame_busca, text=" Pesquisar", 
                                      command=self.search_books)
        self.search_button.grid(row=0, column=2, padx=(5, 10))
        
        self.clear_search_button = ttk.Button(self.frame_busca, text=" Mostrar Todos", 
                                           command=self.show_all_books)
        self.clear_search_button.grid(row=0, column=3, padx=(5, 10))
        
        self.random_book_button = ttk.Button(self.frame_busca, text=" Livro Aleatório", 
                                          command=self.show_random_book)
        self.random_book_button.grid(row=0, column=4, padx=(5, 10))
        
        # Linha 2: Ordenação
        ttk.Label(self.frame_busca, text="Ordenar por:", 
                 font=('Arial', 10, 'bold')).grid(row=1, column=0, sticky=tk.W, pady=(15, 0))
        
        sort_frame = ttk.Frame(self.frame_busca)
        sort_frame.grid(row=1, column=1, columnspan=4, sticky=tk.W, pady=(15, 0))
        
        ttk.Button(sort_frame, text=" Título", 
                  command=lambda: self.sort_books('title')).pack(side=tk.LEFT, padx=(0, 5))
        ttk.Button(sort_frame, text=" Autor", 
                  command=lambda: self.sort_books('author')).pack(side=tk.LEFT, padx=(0, 5))
        ttk.Button(sort_frame, text=" Ano", 
                  command=lambda: self.sort_books('year')).pack(side=tk.LEFT, padx=(0, 5))
        ttk.Button(sort_frame, text=" Gênero", 
                  command=lambda: self.sort_books('genre')).pack(side=tk.LEFT, padx=(0, 5))
        
    def create_lista_frame(self, parent):
        """Frame da lista de livros"""
        self.frame_lista = ttk.LabelFrame(parent, text=" Catálogo de Livros", 
                                        padding="10", relief=tk.GROOVE)
        self.frame_lista.pack(fill=tk.BOTH, expand=True)
        
        # Controles da lista
        controls_frame = ttk.Frame(self.frame_lista)
        controls_frame.pack(fill=tk.X, pady=(0, 10))
        
        ttk.Label(controls_frame, text="Ações:", 
                 font=('Arial', 10, 'bold')).pack(side=tk.LEFT)
        
        self.remove_button = ttk.Button(controls_frame, text=" Remover Selecionado", 
                                      command=self.remove_book)
        self.remove_button.pack(side=tk.LEFT, padx=(10, 0))
        
        self.edit_button = ttk.Button(controls_frame, text=" Editar Selecionado", 
                                    command=self.editar_livro)
        self.edit_button.pack(side=tk.LEFT, padx=(10, 0))
        
        # Treeview para exibir os livros
        tree_frame = ttk.Frame(self.frame_lista)
        tree_frame.pack(fill=tk.BOTH, expand=True)
        
        # Criar a treeview com scrollbar
        self.tree = ttk.Treeview(tree_frame, columns=('ISBN', 'Título', 'Autor', 'Ano', 'Gênero'), 
                                show='headings', height=15)
        
        # Definir headings
        self.tree.heading('ISBN', text='ISBN')
        self.tree.heading('Título', text='Título')
        self.tree.heading('Autor', text='Autor')
        self.tree.heading('Ano', text='Ano')
        self.tree.heading('Gênero', text='Gênero')
        
        # Definir largura das colunas
        self.tree.column('ISBN', width=120)
        self.tree.column('Título', width=250)
        self.tree.column('Autor', width=180)
        self.tree.column('Ano', width=80)
        self.tree.column('Gênero', width=120)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscroll=scrollbar.set)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        # Bind duplo clique para edição rápida
        self.tree.bind('<Double-1>', self.on_double_click)
        
    #  DESAFIO 3: VALIDAÇÃO EM TEMPO REAL
    def validar_campo_ano(self, event=None):
        """Valida o campo ano em tempo real"""
        year = self.year_entry.get().strip()
        
        if not year:
            self.year_entry.configure(foreground='black')
            self.year_validation_label.config(text="")
            return True
        
        try:
            year_int = int(year)
            current_year = 2024
            
            if 1000 <= year_int <= current_year:
                self.year_entry.configure(foreground='green')
                self.year_validation_label.config(text=" Ano válido", foreground='green')
                return True
            else:
                self.year_entry.configure(foreground='red')
                self.year_validation_label.config(text=f" Ano deve estar entre 1000-{current_year}", 
                                                foreground='red')
                return False
        except ValueError:
            self.year_entry.configure(foreground='red')
            self.year_validation_label.config(text=" Digite apenas números", foreground='red')
            return False
    
    def validar_campo_titulo(self, event=None):
        """Valida o campo título em tempo real"""
        title = self.title_entry.get().strip()
        if title and len(title) >= 2:
            self.title_entry.configure(foreground='green')
        elif title:
            self.title_entry.configure(foreground='red')
        else:
            self.title_entry.configure(foreground='black')
    
    def validar_campo_autor(self, event=None):
        """Valida o campo autor em tempo real"""
        author = self.author_entry.get().strip()
        if author and len(author) >= 2:
            self.author_entry.configure(foreground='green')
        elif author:
            self.author_entry.configure(foreground='red')
        else:
            self.author_entry.configure(foreground='black')
    
    # 🎯 DESAFIO 4: VALIDAÇÃO DE ISBN
    def validar_isbn(self, isbn: str) -> bool:
        """Valida o formato do ISBN"""
        if not isbn.strip():  # ISBN é opcional
            return True
            
        clean_isbn = isbn.replace('-', '').strip()
        
        # Verifica se tem 10 ou 13 dígitos e contém apenas números (e X para ISBN-10)
        if len(clean_isbn) == 10:
            return all(c in '0123456789Xx' for c in clean_isbn)
        elif len(clean_isbn) == 13:
            return clean_isbn.isdigit()
        else:
            return False
    
    # DESAFIO EXTRA: GERAR ISBN FAKE
    def gerar_isbn_fake(self):
        """Gera um ISBN fake para testes"""
        import random
        
        # Escolher entre ISBN-10 ou ISBN-13
        if random.choice([True, False]):
            # ISBN-13
            isbn = "978" + "".join(str(random.randint(0, 9)) for _ in range(10))
        else:
            # ISBN-10
            isbn = "".join(str(random.randint(0, 9)) for _ in range(9))
            isbn += str(random.randint(0, 9))  # Último dígito
            
        self.isbn_entry.delete(0, tk.END)
        self.isbn_entry.insert(0, isbn)
        
        self.show_feedback("ISBN fake gerado com sucesso!", "blue")
    
    def show_feedback(self, message: str, color: str = "green"):
        """Exibe mensagem de feedback visual"""
        color_map = {
            "green": "#28a745",
            "red": "#dc3545", 
            "blue": "#007bff",
            "orange": "#fd7e14",
            "purple": "#6f42c1"
        }
        self.feedback_label.config(text=message, foreground=color_map.get(color, "green"))
        self.root.after(4000, lambda: self.feedback_label.config(text="Sistema pronto", foreground="#6c757d"))
    
    #  DESAFIO 2: MESSAGEBOXES PROFISSIONAIS
    def show_message(self, title: str, message: str, type: str = "info"):
        """Exibe messagebox profissional"""
        if type == "info":
            messagebox.showinfo(title, message)
        elif type == "error":
            messagebox.showerror(title, message)
        elif type == "warning":
            messagebox.showwarning(title, message)
        elif type == "question":
            return messagebox.askyesno(title, message)
        return True
    
    def update_book_count(self):
        """Atualiza o contador de livros"""
        count = len(self.books)
        self.book_count_label.config(text=f"Total de Livros: {count}")
        
        # Atualizar status do sistema
        if count == 0:
            self.system_status.config(text="  Nenhum livro cadastrado", foreground="#fd7e14")
        else:
            self.system_status.config(text=f" {count} livro(s) cadastrado(s)", foreground="#28a745")
    
    def add_book(self):
        """Adiciona um livro à lista"""
        title = self.title_entry.get().strip()
        author = self.author_entry.get().strip()
        year = self.year_entry.get().strip()
        genre = self.genre_combo.get()
        isbn = self.isbn_entry.get().strip()
        
        # Validações
        if not title:
            self.show_message("Erro de Validação", "O título é obrigatório!", "error")
            self.title_entry.focus()
            return
        
        if not author:
            self.show_message("Erro de Validação", "O autor é obrigatório!", "error")
            self.author_entry.focus()
            return
        
        if not year:
            self.show_message("Erro de Validação", "O ano é obrigatório!", "error")
            self.year_entry.focus()
            return
        
        if not self.validar_campo_ano():
            self.show_message("Erro de Validação", "Por favor, insira um ano válido!", "error")
            self.year_entry.focus()
            return
        
        if not genre:
            self.show_message("Erro de Validação", "Por favor, selecione um gênero!", "error")
            self.genre_combo.focus()
            return
        
        if not self.validar_isbn(isbn):
            self.show_message("Erro de Validação", 
                            "ISBN inválido! Deve ter 10 ou 13 caracteres (apenas números e hífens).", 
                            "error")
            self.isbn_entry.focus()
            return
        
        # Adicionar livro à lista
        book = {
            'isbn': isbn,
            'title': title,
            'author': author,
            'year': int(year),
            'genre': genre
        }
        self.books.append(book)
        
        # Atualizar interface
        self.update_treeview()
        self.update_book_count()
        
        #  DESAFIO 2: MESSAGEBOX DE SUCESSO
        self.show_message("Sucesso!", f"Livro '{title}' adicionado com sucesso!", "info")
        
        #  DESAFIO 5: LIMPEZA INTELIGENTE
        self.limpar_campos()
        
    def search_books(self):
        """Pesquisa livros usando busca linear e destaca resultados"""
        search_term = self.search_entry.get().strip().lower()
        
        if not search_term:
            self.show_all_books()
            return
        
        # Busca linear nos livros
        results = []
        for book in self.books:
            if (search_term in book['title'].lower() or 
                search_term in book['author'].lower() or
                search_term in str(book['year']) or
                search_term in book['genre'].lower() or
                search_term in book['isbn'].lower()):
                results.append(book)
        
        # Atualizar treeview com resultados
        self.update_treeview(results)
        
        # Destacar resultados na pesquisa
        self.highlight_search_results(search_term)
        
        # Feedback
        if results:
            self.show_feedback(f" Encontrados {len(results)} livro(s) para '{search_term}'", "blue")
        else:
            self.show_feedback(f" Nenhum livro encontrado para '{search_term}'", "orange")
        
    def highlight_search_results(self, search_term: str):
        """Destaca os resultados da pesquisa na treeview"""
        for item in self.tree.get_children():
            values = [str(v).lower() for v in self.tree.item(item)['values']]
            if any(search_term in value for value in values):
                self.tree.tag_configure('highlight', background='#fff3cd')
                self.tree.item(item, tags=('highlight',))
            else:
                self.tree.item(item, tags=())
        
    def show_all_books(self):
        """Mostra todos os livros"""
        self.search_entry.delete(0, tk.END)
        self.update_treeview()
        self.show_feedback(" Mostrando todos os livros", "green")
        
    def show_random_book(self):
        """Exibe um livro aleatório do catálogo"""
        if not self.books:
            self.show_message("Aviso", "Nenhum livro no catálogo para selecionar!", "warning")
            return
        
        random_book = random.choice(self.books)
        
        # Limpar seleção anterior
        for item in self.tree.selection():
            self.tree.selection_remove(item)
        
        # Encontrar e selecionar o livro aleatório na treeview
        for item in self.tree.get_children():
            values = self.tree.item(item)['values']
            if (values[1] == random_book['title'] and 
                values[2] == random_book['author'] and 
                values[3] == random_book['year']):
                self.tree.selection_add(item)
                self.tree.focus(item)
                self.tree.see(item)
                break
        
        #  DESAFIO 2: MESSAGEBOX INFORMATIVA
        self.show_message("Livro Aleatório", 
                         f" Livro selecionado:\n\n"
                         f"Título: {random_book['title']}\n"
                         f"Autor: {random_book['author']}\n"
                         f"Ano: {random_book['year']}\n"
                         f"Gênero: {random_book['genre']}", "info")
        
    def sort_books(self, key: str):
        """Ordena os livros por título, autor, ano ou gênero"""
        if key == 'year':
            self.books.sort(key=lambda x: x[key])
        else:
            self.books.sort(key=lambda x: x[key].lower())
        
        self.update_treeview()
        self.show_feedback(f" Livros ordenados por {key}", "green")
        
    def remove_book(self):
        """Remove o livro selecionado"""
        selected_item = self.tree.selection()
        
        if not selected_item:
            self.show_message("Aviso", "Por favor, selecione um livro para remover!", "warning")
            return
        
        #  DESAFIO 2: MESSAGEBOX DE CONFIRMAÇÃO
        item = self.tree.item(selected_item[0])
        book_title = item['values'][1]
        
        if self.show_message("Confirmar Remoção", 
                           f"Tem certeza que deseja remover o livro '{book_title}'?", "question"):
            
            # Encontrar índice do livro
            index = -1
            for i, book in enumerate(self.books):
                if (book['title'] == item['values'][1] and 
                    book['author'] == item['values'][2] and 
                    book['year'] == int(item['values'][3])):
                    index = i
                    break
            
            if index != -1:
                # Remover da lista
                removed_book = self.books.pop(index)
                
                # Atualizar interface
                self.update_treeview()
                self.update_book_count()
                
                # Feedback
                self.show_message("Sucesso", f"Livro '{removed_book['title']}' removido com sucesso!", "info")
    
    def editar_livro(self):
        """Edita o livro selecionado"""
        selected_item = self.tree.selection()
        if not selected_item:
            self.show_message("Aviso", "Por favor, selecione um livro para editar!", "warning")
            return
            
        self.on_double_click(None)
    
    def on_double_click(self, event):
        """Edita o livro selecionado com duplo clique"""
        selected_item = self.tree.selection()
        if selected_item:
            item = self.tree.item(selected_item[0])
            values = item['values']
            
            # Preencher campos de entrada com dados do livro selecionado
            self.title_entry.delete(0, tk.END)
            self.title_entry.insert(0, values[1]) 
            
            self.author_entry.delete(0, tk.END)
            self.author_entry_insert(0, values[3]) 
            self.year_entry.delete(0, tk.END)
            self.year_entry.insert(0, values[3])
            
            self.genre_combo.set(values[4])
            
            self.isbn_entry.delete(0, tk.END)
            self.isbn_entry.insert(0, values[0])
            
            # Remover o livro antigo
            self.remove_book()
            
            # Feedback
            self.show_feedback(" Modo edição: Preencha os campos e clique em 'Adicionar Livro'", "blue")
    
    #  DESAFIO 5: LIMPEZA INTELIGENTE
    def limpar_campos(self):
        """Limpa todos os campos de entrada e reseta validações"""
        self.title_entry.delete(0, tk.END)
        self.author_entry.delete(0, tk.END)
        self.year_entry.delete(0, tk.END)
        self.isbn_entry.delete(0, tk.END)
        self.genre_combo.set("")
        
        # Resetar cores de validação
        self.title_entry.configure(foreground='black')
        self.author_entry.configure(foreground='black')
        self.year_entry.configure(foreground='black')
        self.year_validation_label.config(text="")
        
        # Focar no campo título
        self.title_entry.focus()
        
        self.show_feedback("Campos limpos com sucesso!", "green")
    
    def update_treeview(self, books_list=None):
        """Atualiza a treeview com a lista de livros"""
        # Limpar treeview
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Usar lista fornecida ou lista completa
        display_books = books_list if books_list is not None else self.books
        
        # Adicionar livros à treeview
        for book in display_books:
            self.tree.insert('', tk.END, values=(
                book['isbn'],
                book['title'], 
                book['author'], 
                book['year'],
                book['genre']
            ))
    
    def run(self):
        """Executa a aplicação"""
        # Configurar estilo para botão de destaque
        style = ttk.Style()
        style.configure('Accent.TButton', foreground='white', background='#007bff')
        
        self.root.mainloop()

# Criar e executar a aplicação
if __name__ == "__main__":
    app = BookstoreSystem()
    app.run()
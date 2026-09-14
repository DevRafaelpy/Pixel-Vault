import sqlite3
import tkinter as tk
from tkinter import messagebox, ttk

# Nome do banco de dados SQLite
DB_FILE = "pixel_vault.db"


class PixelVaultApp:

  def __init__(self, root):
    self.root = root
    self.root.title("👾 PixelVault - Sua Coleção Gamer")
    self.root.geometry("900x600")
    self.root.configure(bg="#121218")

    # Inicializa o Banco de Dados
    self.init_db()

    # Estilos TTK customizados
    self.setup_styles()

    # Carrega dados do banco
    self.games = self.load_data()

    # Construção da Interface
    self.create_header()
    self.create_stats_bar()
    self.create_controls()
    self.create_table()
    self.create_footer()

    # Atualizar dados e tabela
    self.refresh_table()
    self.update_stats()

  def init_db(self):
    """Cria a tabela no SQLite caso ela não exista"""
    with sqlite3.connect(DB_FILE) as conn:
      cursor = conn.cursor()
      cursor.execute("""
                CREATE TABLE IF NOT EXISTS games (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    platform TEXT NOT NULL,
                    genre TEXT NOT NULL,
                    rating REAL NOT NULL,
                    status TEXT NOT NULL
                )
            """)
      conn.commit()

      # Insere dados padrão se o banco estiver vazio
      cursor.execute("SELECT COUNT(*) FROM games")
      if cursor.fetchone()[0] == 0:
        default_games = [
            (
                "The Legend of Zelda: Tears of the Kingdom",
                "Nintendo Switch",
                "Aventura",
                10.0,
                "Zerado 🏆",
            ),
            ("Elden Ring", "PC", "RPG / Soulslike", 9.5, "Jogando 🎮"),
            ("Cyberpunk 2077", "PC", "RPG", 8.5, "Na Fila ⏳"),
        ]
        cursor.executemany(
            """
                    INSERT INTO games (title, platform, genre, rating, status)
                    VALUES (?, ?, ?, ?, ?)
                """,
            default_games,
        )
        conn.commit()

  def setup_styles(self):
    self.style = ttk.Style()
    self.style.theme_use("clam")

    self.style.configure(
        "Treeview",
        background="#1e1e28",
        foreground="#ffffff",
        fieldbackground="#1e1e28",
        rowheight=28,
        font=("Consolas", 10),
    )
    self.style.configure(
        "Treeview.Heading",
        background="#2a2a3a",
        foreground="#00ffcc",
        font=("Impact", 11),
    )
    self.style.map("Treeview", background=[("selected", "#ff007f")])

    self.style.configure(
        "Neon.Horizontal.TProgressbar",
        troughcolor="#1e1e28",
        bordercolor="#121218",
        background="#00ffcc",
        lightcolor="#00ffcc",
        darkcolor="#00ffcc",
    )

  def create_header(self):
    header_frame = tk.Frame(self.root, bg="#121218", pady=10)
    header_frame.pack(fill="x")

    tk.Label(
        header_frame,
        text="🎮 PIXEL VAULT 🎮",
        font=("Impact", 28, "bold"),
        fg="#ff007f",
        bg="#121218",
    ).pack()
    tk.Label(
        header_frame,
        text="[ Guardião Definitivo da Sua Coleção de Jogos ]",
        font=("Consolas", 10, "italic"),
        fg="#00ffcc",
        bg="#121218",
    ).pack()

  def create_stats_bar(self):
    stats_frame = tk.Frame(
        self.root, bg="#1e1e28", bd=2, relief="groove", padx=15, pady=10
    )
    stats_frame.pack(fill="x", padx=20, pady=5)

    self.lbl_total = tk.Label(
        stats_frame,
        text="Total: 0",
        font=("Consolas", 11, "bold"),
        fg="#ffffff",
        bg="#1e1e28",
    )
    self.lbl_total.pack(side="left", expand=True)

    self.lbl_zerados = tk.Label(
        stats_frame,
        text="Zerados: 0",
        font=("Consolas", 11, "bold"),
        fg="#00ffcc",
        bg="#1e1e28",
    )
    self.lbl_zerados.pack(side="left", expand=True)

    self.lbl_rating = tk.Label(
        stats_frame,
        text="Nota Média: 0.0 ⭐",
        font=("Consolas", 11, "bold"),
        fg="#ffcc00",
        bg="#1e1e28",
    )
    self.lbl_rating.pack(side="left", expand=True)

    progress_box = tk.Frame(stats_frame, bg="#1e1e28")
    progress_box.pack(side="right", padx=10)

    tk.Label(
        progress_box,
        text="Taxa Zerada:",
        font=("Consolas", 9),
        fg="#aaaaaa",
        bg="#1e1e28",
    ).pack(anchor="w")

    self.progress = ttk.Progressbar(
        progress_box,
        style="Neon.Horizontal.TProgressbar",
        orient="horizontal",
        length=140,
        mode="determinate",
    )
    self.progress.pack()

  def create_controls(self):
    ctrl_frame = tk.Frame(self.root, bg="#121218", pady=10)
    ctrl_frame.pack(fill="x", padx=20)

    tk.Button(
        ctrl_frame,
        text="➕ ADICIONAR JOGO",
        font=("Consolas", 10, "bold"),
        bg="#00ffcc",
        fg="#121218",
        activebackground="#00cca3",
        cursor="hand2",
        command=self.add_game_dialog,
        bd=0,
        padx=15,
        pady=6,
    ).pack(side="left", padx=5)

    tk.Button(
        ctrl_frame,
        text="🗑️ REMOVER SELECIONADO",
        font=("Consolas", 10, "bold"),
        bg="#ff007f",
        fg="#ffffff",
        activebackground="#cc0066",
        cursor="hand2",
        command=self.remove_game,
        bd=0,
        padx=15,
        pady=6,
    ).pack(side="left", padx=5)

    tk.Label(
        ctrl_frame,
        text="🔍 Buscar:",
        font=("Consolas", 10, "bold"),
        fg="#ffffff",
        bg="#121218",
    ).pack(side="left", padx=(20, 5))

    self.search_var = tk.StringVar()
    self.search_var.trace_add("write", self.filter_table)
    tk.Entry(
        ctrl_frame,
        textvariable=self.search_var,
        font=("Consolas", 10),
        bg="#1e1e28",
        fg="#ffffff",
        insertbackground="#ffffff",
        bd=1,
        relief="solid",
    ).pack(side="left", fill="x", expand=True, padx=5)

  def create_table(self):
    table_frame = tk.Frame(self.root, bg="#121218")
    table_frame.pack(fill="both", expand=True, padx=20, pady=5)

    columns = ("id", "title", "platform", "genre", "rating", "status")
    self.tree = ttk.Treeview(
        table_frame, columns=columns, show="headings", selectmode="browse"
    )

    self.tree.heading("id", text="ID")
    self.tree.heading("title", text="TÍTULO DO JOGO")
    self.tree.heading("platform", text="PLATAFORMA")
    self.tree.heading("genre", text="GÊNERO")
    self.tree.heading("rating", text="NOTA")
    self.tree.heading("status", text="STATUS")

    self.tree.column("id", width=40, anchor="center")
    self.tree.column("title", width=240)
    self.tree.column("platform", width=120, anchor="center")
    self.tree.column("genre", width=130, anchor="center")
    self.tree.column("rating", width=80, anchor="center")
    self.tree.column("status", width=130, anchor="center")

    scrollbar = ttk.Scrollbar(
        table_frame, orient="vertical", command=self.tree.yview
    )
    self.tree.configure(yscrollcommand=scrollbar.set)

    self.tree.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

  def create_footer(self):
    tk.Label(
        self.root,
        text="PixelVault v1.0 • SQLite & Tkinter",
        font=("Consolas", 8),
        fg="#666688",
        bg="#121218",
        pady=8,
    ).pack()

  def add_game_dialog(self):
    dialog = tk.Toplevel(self.root)
    dialog.title("Novo Registro - PixelVault")
    dialog.geometry("380x420")
    dialog.configure(bg="#1e1e28")
    dialog.transient(self.root)
    dialog.grab_set()

    def create_label(text):
      return tk.Label(
          dialog,
          text=text,
          font=("Consolas", 10, "bold"),
          fg="#00ffcc",
          bg="#1e1e28",
      )

    create_label("Nome do Jogo:").pack(anchor="w", padx=20, pady=(15, 2))
    ent_title = tk.Entry(
        dialog, font=("Consolas", 10), bg="#2a2a3a", fg="#ffffff", bd=1
    )
    ent_title.pack(fill="x", padx=20)

    create_label("Plataforma:").pack(anchor="w", padx=20, pady=(10, 2))
    cb_platform = ttk.Combobox(
        dialog,
        values=[
            "PC",
            "PlayStation 5",
            "Xbox Series",
            "Nintendo Switch",
            "Retro",
            "Outro",
        ],
        state="readonly",
    )
    cb_platform.set("PC")
    cb_platform.pack(fill="x", padx=20)

    create_label("Gênero:").pack(anchor="w", padx=20, pady=(10, 2))
    ent_genre = tk.Entry(
        dialog, font=("Consolas", 10), bg="#2a2a3a", fg="#ffffff", bd=1
    )
    ent_genre.pack(fill="x", padx=20)

    create_label("Nota (0 a 10):").pack(anchor="w", padx=20, pady=(10, 2))
    spin_rating = tk.Spinbox(
        dialog,
        from_=0,
        to=10,
        increment=0.5,
        font=("Consolas", 10),
        bg="#2a2a3a",
        fg="#ffffff",
        bd=1,
    )
    spin_rating.pack(fill="x", padx=20)

    create_label("Status:").pack(anchor="w", padx=20, pady=(10, 2))
    cb_status = ttk.Combobox(
        dialog,
        values=["Na Fila ⏳", "Jogando 🎮", "Zerado 🏆"],
        state="readonly",
    )
    cb_status.set("Jogando 🎮")
    cb_status.pack(fill="x", padx=20)

    def save():
      title = ent_title.get().strip()
      genre = ent_genre.get().strip() or "N/A"
      platform = cb_platform.get()
      status = cb_status.get()

      try:
        rating = float(spin_rating.get())
        if not (0 <= rating <= 10):
          raise ValueError()
      except ValueError:
        messagebox.showerror(
            "Erro de Validação", "A nota deve ser um número entre 0 e 10!"
        )
        return

      if not title:
        messagebox.showwarning(
            "Aviso", "Por favor, digite o nome do jogo!", parent=dialog
        )
        return

      # Inserção direta no SQL
      with sqlite3.connect(DB_FILE) as conn:
        cursor = conn.cursor()
        cursor.execute(
            """
                    INSERT INTO games (title, platform, genre, rating, status)
                    VALUES (?, ?, ?, ?, ?)
                """,
            (title, platform, genre, rating, status),
        )
        conn.commit()

      self.games = self.load_data()
      self.refresh_table()
      self.update_stats()

      messagebox.showinfo(
          "Sucesso!", f"'{title}' foi guardado no SQL!", parent=dialog
      )
      dialog.destroy()

    tk.Button(
        dialog,
        text="GRAVAR NO VAULT",
        font=("Consolas", 11, "bold"),
        bg="#ff007f",
        fg="#ffffff",
        activebackground="#cc0066",
        cursor="hand2",
        command=save,
        bd=0,
        pady=8,
    ).pack(fill="x", padx=20, pady=20)

  def remove_game(self):
    selected = self.tree.selection()
    if not selected:
      messagebox.showwarning(
          "Aviso", "Selecione um jogo na tabela para remover!"
      )
      return

    item = self.tree.item(selected[0])
    game_id = item["values"][0]
    game_title = item["values"][1]

    if messagebox.askyesno(
        "Confirmar Remoção",
        f"Tem certeza que deseja deletar '{game_title}' do banco?",
    ):
      # Remoção no SQL pelo ID
      with sqlite3.connect(DB_FILE) as conn:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM games WHERE id = ?", (game_id,))
        conn.commit()

      self.games = self.load_data()
      self.refresh_table()
      self.update_stats()
      messagebox.showinfo("Deletado", f"'{game_title}' foi removido.")

  def filter_table(self, *args):
    query = self.search_var.get().lower()
    self.refresh_table(filter_query=query)

  def refresh_table(self, filter_query=""):
    for item in self.tree.get_children():
      self.tree.delete(item)

    for game in self.games:
      if filter_query in game["title"].lower():
        self.tree.insert(
            "",
            "end",
            values=(
                game["id"],
                game["title"],
                game["platform"],
                game["genre"],
                f"{game['rating']:.1f}",
                game["status"],
            ),
        )

  def update_stats(self):
    total = len(self.games)
    zerados = sum(1 for g in self.games if "Zerado" in g["status"])
    avg_rating = (
        (sum(g["rating"] for g in self.games) / total) if total > 0 else 0.0
    )

    self.lbl_total.config(text=f"Total: {total}")
    self.lbl_zerados.config(text=f"Zerados: {zerados}")
    self.lbl_rating.config(text=f"Nota Média: {avg_rating:.1f} ⭐")
    self.progress["value"] = (zerados / total * 100) if total > 0 else 0

  def load_data(self):
    """Lê todos os registros da tabela no SQLite"""
    with sqlite3.connect(DB_FILE) as conn:
      cursor = conn.cursor()
      cursor.execute(
          "SELECT id, title, platform, genre, rating, status FROM games"
      )
      rows = cursor.fetchall()

    return [
        {
            "id": r[0],
            "title": r[1],
            "platform": r[2],
            "genre": r[3],
            "rating": r[4],
            "status": r[5],
        }
        for r in rows
    ]


if __name__ == "__main__":
  root = tk.Tk()
  app = PixelVaultApp(root)
  root.mainloop()
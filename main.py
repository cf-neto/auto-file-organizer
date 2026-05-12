# =========================================
# DESAFIO: ORGANIZADOR DE DOWNLOADS
# =========================================

from pathlib import Path
import shutil
from colorama import Fore, Style, init
import time
import tkinter as tk
import threading

init(autoreset=True)


# TIMER
start_timer = time.time()
finished = False


# ORGANIZER
class DownloadOrganizer:
    def __init__(self):
        self.downloads_dir = Path.home() / "Downloads"

        self.category_count = {
            "images": 0,
            "videos": 0,
            "spreadsheets": 0,
            "musics": 0,
            "documents": 0,
            "pixel_art": 0,
            "fonts": 0,
            "installers": 0,
            "zip_folders": 0,
        }

        self.moved_files = 0

        # Mapeamento
        self.mapping = {

            # Imagens
            ".png":  ("images",       Fore.YELLOW),
            ".jpg":  ("images",       Fore.YELLOW),
            ".jpeg": ("images",       Fore.YELLOW),
            ".gif":  ("images",       Fore.YELLOW),
            ".webp": ("images",       Fore.YELLOW),

            # Vídeos
            ".mp4":  ("videos",       Fore.MAGENTA),
            ".mov":  ("videos",       Fore.MAGENTA),

            # Planilhas
            ".xlsx": ("spreadsheets", Fore.BLUE),
            ".csv":  ("spreadsheets", Fore.BLUE),

            # Músicas
            ".mp3":  ("musics",       Fore.GREEN),
            ".wav":  ("musics",       Fore.GREEN),
            ".m4a":  ("musics",       Fore.GREEN),

            # Documentos
            ".pdf":  ("documents",    Fore.WHITE),
            ".docx": ("documents",    Fore.WHITE),
            ".txt":  ("documents",    Fore.WHITE),

            # Pixel Art
            ".ase":  ("pixel_art",    Fore.RED),

            # Fontes
            ".ttf":  ("fonts",        Fore.CYAN),

            # Instaladores
            ".exe":  ("installers",   Fore.RED),
            ".msi":  ("installers",   Fore.RED),

            # Compactados
            ".zip":  ("zip_folders",  Fore.BLUE),
        }

    def get_unique_path(self, path: Path) -> Path:

        if not path.exists():
            return path

        stem = path.stem
        suffix = path.suffix
        parent = path.parent

        counter = 1

        while True:

            new_path = parent / f"{stem} ({counter}){suffix}"

            if not new_path.exists():
                return new_path

            counter += 1

    def log_move(self, file_name: str, folder_name: str, color: str):

        print(
            f"{Fore.GREEN}[MOVED]{Style.RESET_ALL} "
            f"{color}{file_name}{Style.RESET_ALL} "
            f"-> "
            f"{Fore.CYAN}{folder_name}/{Style.RESET_ALL}"
        )

    def organize(self):

        for file in self.downloads_dir.iterdir():

            if file.is_dir() or file.name.startswith("."):
                continue

            suffix = file.suffix.lower()

            if suffix not in self.mapping:
                continue

            folder_name, color = self.mapping[suffix]

            dest_dir = self.downloads_dir / folder_name

            dest_dir.mkdir(exist_ok=True)

            destination = self.get_unique_path(
                dest_dir / file.name
            )

            shutil.move(file, destination)

            self.moved_files += 1

            self.category_count[folder_name] += 1

            self.log_move(
                file.name,
                folder_name,
                color
            )


# TAMANHO JANELA
width = 400
height = 200


# JANELA
root = tk.Tk()

# CENTRALIZAR
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()

x = (screen_width // 2) - (width // 2)
y = (screen_height // 2) - (height // 2)

root.geometry(f"{width}x{height}+{x}+{y}")

# CONFIG
root.configure(bg="#111111")

root.resizable(False, False)

root.overrideredirect(True)

# CORES
BG = "#111111"
BORDER = "#2a2a2a"

SUBTEXT = "#888888"

TEXT = "#eeeeee"

GREEN = "#4ade80"

# BORDA
outer = tk.Frame(
    root,
    bg=BORDER,
    padx=1,
    pady=1
)

outer.pack(fill="both", expand=True)

inner = tk.Frame(
    outer,
    bg=BG
)

inner.pack(fill="both", expand=True)

# TOP
top = tk.Frame(
    inner,
    bg=BG
)

top.pack(
    fill="x",
    padx=24,
    pady=(18, 0)
)

# BOLINHA VERDE
tk.Label(
    top,
    text="●",
    fg=GREEN,
    bg=BG,
    font=("Segoe UI", 10)
).pack(side="left")

# NOME DO APP
tk.Label(
    top,
    text="Auto Organizer File",
    fg=SUBTEXT,
    bg=BG,
    font=("Segoe UI", 9)
).pack(side="left", padx=6)

# BOTÃO X (FECHAR)
tk.Button(
    top,
    text="✕",
    fg="#555555",
    bg=BG,
    bd=0,
    activebackground=BG,
    activeforeground=TEXT,
    font=("Segoe UI", 10),
    cursor="hand2",
    command=root.destroy
).pack(side="right")

# LINHA
tk.Frame(
    inner,
    bg=BORDER,
    height=1
).pack(fill="x", pady=14)

# TEXTO PRINCIPAL
title_label = tk.Label(
    inner,
    text="Organizando arquivos...",
    fg=TEXT,
    bg=BG,
    font=("Segoe UI", 18, "bold")
)

title_label.pack(
    anchor="w",
    padx=24
)

# SUBTEXTO
status_label = tk.Label(
    inner,
    text="Aguarde enquanto os arquivos são organizados.",
    fg=SUBTEXT,
    bg=BG,
    font=("Segoe UI", 9)
)

status_label.pack(
    anchor="w",
    padx=24,
    pady=(6, 0)
)

# TIMER LABEL
timer_label = tk.Label(
    inner,
    text="Tempo de execução: 0.00s",
    fg=SUBTEXT,
    bg=BG,
    font=("Segoe UI", 8, "italic")
)

timer_label.pack(
    anchor="w",
    padx=24,
    pady=(4, 0)
)

# BARRA DE PROGRESSO
progress_bg = tk.Frame(
    inner,
    bg="#1a1a1a",
    height=8
)

progress_bg.pack(
    fill="x",
    padx=24,
    pady=(20, 0)
)

progress_fill = tk.Frame(
    progress_bg,
    bg=GREEN,
    width=0,
    height=8
)

progress_fill.pack(side="left")

# TIMER UPDATE
def update_timer():

    current_time = time.time() - start_timer

    if not finished:

        timer_label.config(
            text=f"Tempo de execução: {current_time:.2f}s"
        )

        root.after(
            50,
            update_timer
        )

    else:

        timer_label.config(
            text=f"Concluído em {current_time:.2f}s"
        )

# ANIMAÇÃO BARRA
progress_value = 0

def animate_progress():

    global progress_value

    if not finished:

        progress_value += 1

        if progress_value > 360:
            progress_value = 360

        progress_fill.config(
            width=progress_value
        )

        root.after(
            20,
            animate_progress
        )

# =========================================
# ORGANIZAÇÃO
# =========================================

def run_organizer():

    global finished

    organizer = DownloadOrganizer()

    organizer.organize()

    finished = True

    title_label.config(
        text="Operação concluída."
    )

    status_label.config(
        text="Os arquivos foram organizados com sucesso."
    )

    progress_fill.config(width=360)


# THREAD
thread = threading.Thread(
    target=run_organizer
)

thread.start()


# INICIAR
update_timer()

animate_progress()

root.mainloop()
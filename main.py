# =========================================
# DESAFIO: ORGANIZADOR DE DOWNLOADS
# =========================================

from pathlib import Path
import shutil
from colorama import Fore, Style, init
import time

init(autoreset=True)

start_timer = time.time()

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

        # Mapeamento centralizado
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
            # Pixel art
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
        stem, suffix, parent = path.stem, path.suffix, path.parent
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
            if file.is_dir() or file.name.startswith('.'):
                continue

            suffix = file.suffix.lower()

            if suffix not in self.mapping:
                continue

            folder_name, color = self.mapping[suffix]
            dest_dir = self.downloads_dir / folder_name
            dest_dir.mkdir(exist_ok=True)

            destination = self.get_unique_path(dest_dir / file.name)
            shutil.move(file, destination)

            self.moved_files += 1
            self.category_count[folder_name] += 1
            self.log_move(file.name, folder_name, color)


# Execução
organizer = DownloadOrganizer()
organizer.organize()

# Timer
timer = time.time() - start_timer

# Resumo
print(f"\n{Fore.CYAN}[SUMMARY BY CATEGORY]{Style.RESET_ALL}")
for category, total in organizer.category_count.items():
    if total > 0:
        print(f"{Fore.WHITE}{category}:{Style.RESET_ALL} {Fore.GREEN}{total}{Style.RESET_ALL}")

print(
    f"\n{Fore.GREEN}[FINISHED]{Style.RESET_ALL} "
    f"Execution completed in {Fore.CYAN}{timer:.3f}s{Style.RESET_ALL}"
)
print(
    f"{Fore.YELLOW}[FILES MOVED]{Style.RESET_ALL} "
    f"{organizer.moved_files}\n"
)
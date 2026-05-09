# =========================================
# DESAFIO: ORGANIZADOR DE DOWNLOADS
# =========================================
#
# Objetivo:
# Organizar automaticamente os arquivos
# da pasta Downloads.
#
# Exemplos:
# foto.png   -> imagens/
# musica.mp3 -> musicas/
# arquivo.pdf -> documentos/
#
# Regras:
# - usar pathlib.Path
# - usar .suffix
# - criar pastas automaticamente
# - ignorar arquivos já organizados
#
#
# =========================================

from pathlib import Path
import shutil
from colorama import Fore, Style, init
import time

init(autoreset=True)

start_timer = time.time()

class DownloadOrganizer:
    def __init__(self):
        # Download folder
        self.downloads_dir = Path.home() / "Downloads"

        # destination folder
        self.images_dir = self.downloads_dir / "images"
        self.videos_dir = self.downloads_dir / "videos"
        self.documents_dir = self.downloads_dir  / "documents"

        self.category_count = {
            "images": 0,
            "videos": 0,
            "spreadsheets": 0,
            "musics": 0,
            "documents": 0,
            "pixel_art": 0,
            "fonts": 0,
            "installers": 0,
            "zip_folders": 0
        }
        self.moved_files = 0


    def create_folders(self):
        self.images_dir.mkdir(exist_ok=True)
        self.videos_dir.mkdir(exist_ok=True)
        self.documents_dir.mkdir(exist_ok=True)

    def log_move(self, file_name, folder_name, color):
        print(
            f"{Fore.GREEN}[MOVED]{Style.RESET_ALL} "
            f"{color}{file_name}{Style.RESET_ALL} "
            f"-> "
            f"{Fore.CYAN}{folder_name}/{Style.RESET_ALL}"
        )

    def organize(self):
        for file in self.downloads_dir.iterdir():

            if file.is_dir():
                continue

            suffix = file.suffix.lower()

            # Images
            if suffix in [".png", ".jpg", ".jpeg", ".gif", ".webp"]:
    
                destination = self.images_dir / file.name

                shutil.move(file, destination)
                self.moved_files += 1
                self.category_count["images"] += 1

                self.log_move(file.name, "images", Fore.YELLOW)
            
            # Videos
            elif suffix in [".mp4", ".mov"]:

                destination = self.videos_dir / file.name

                shutil.move(file, destination)
                self.moved_files += 1
                self.category_count["videos"] += 1

                self.log_move(file.name, "videos", Fore.MAGENTA)

            # Spreadsheets
            elif suffix in [".xlsx", ".csv"]:

                spreadsheet_dir = self.downloads_dir / "spreadsheets"
                spreadsheet_dir.mkdir(exist_ok=True)

                destination = spreadsheet_dir / file.name

                shutil.move(file, destination)
                self.moved_files += 1
                self.category_count["spreadsheets"] += 1

                self.log_move(file.name, "spreadsheets", Fore.BLUE)

            # Musics
            elif suffix in [".mp3", ".wav", ".m4a"]:

                music_dir = self.downloads_dir / "musics"
                music_dir.mkdir(exist_ok=True)

                destination = music_dir / file.name

                shutil.move(file, destination)
                self.moved_files += 1
                self.category_count["musics"] += 1

                self.log_move(file.name, "musics", Fore.GREEN)

            # Documents
            elif suffix in [".pdf", ".docx", ".txt"]:

                destination = self.documents_dir / file.name

                shutil.move(file, destination)
                self.moved_files += 1
                self.category_count["documents"] += 1

                self.log_move(file.name, "documents", Fore.WHITE)

            # Pixel art
            elif suffix in [".ase"]:
                
                pixel_art_dir = self.downloads_dir / "pixel_art"
                pixel_art_dir.mkdir(exist_ok=True)

                destination = pixel_art_dir / file.name

                shutil.move(file, destination)
                self.moved_files += 1
                self.category_count["pixel_art"] += 1

                self.log_move(file.name, "pixel_art", Fore.RED)

            # Fonts
            elif suffix in [".ttf"]:
                
                fonts_dir = self.downloads_dir / "fonts"
                fonts_dir.mkdir(exist_ok=True)

                destination = fonts_dir / file.name

                shutil.move(file, destination)
                self.moved_files += 1
                self.category_count["fonts"] += 1

                self.log_move(file.name, "fonts", Fore.CYAN)

            # Installers
            elif suffix in [".exe", ".msi"]:
                
                exe_dir = self.downloads_dir / "installers"
                exe_dir.mkdir(exist_ok=True)

                destination = exe_dir / file.name

                shutil.move(file, destination)
                self.moved_files += 1
                self.category_count["installers"] += 1

                self.log_move(file.name, "installers", Fore.RED)

            # Installers
            elif suffix in [".zip"]:
                
                zip_dir = self.downloads_dir / "zip folders"
                zip_dir.mkdir(exist_ok=True)

                destination = zip_dir / file.name

                shutil.move(file, destination)
                self.moved_files += 1
                self.category_count["zip_folders"] += 1

                self.log_move(file.name, "zip_folders", Fore.BLUE)


# Execution
organizer = DownloadOrganizer()

organizer.create_folders()
organizer.organize()

# Timer
end_timer = time.time()
timer = end_timer - start_timer

# Finished prints
print(f"\n\n{Fore.CYAN}[SUMMARY BY CATEGORY]{Style.RESET_ALL}")

for category, total in organizer.category_count.items():
    if total > 0:
        print(f"{Fore.WHITE}{category}:{Style.RESET_ALL} {Fore.GREEN}{total}{Style.RESET_ALL}")


print(
    f"\n{Fore.GREEN}[FINISHED]{Style.RESET_ALL} "
    f"Execution completed in "
    f"{Fore.CYAN}{timer:.3f}s{Style.RESET_ALL}"
)

print(
    f"{Fore.YELLOW}[FILES MOVED]{Style.RESET_ALL} "
    f"{organizer.moved_files}\n")
# Auto File Organizer

🇺🇸 English | [🇧🇷 Português](README.pt-BR.md)

A Python tool that automatically organizes your **Downloads** folder by moving each file into a subfolder based on its extension. When it runs, it opens a small Tkinter window with a progress bar and a timer, and prints a colored log of every moved file to the terminal.

> ⚠️ **Warning:** the script moves real files, with no confirmation prompt and no undo. Try it on a sample folder first (see [Safe testing](#safe-testing)).

---

## Features

- Detects each file's extension and moves it to the matching category
- Creates destination folders automatically when they don't exist
- Skips subfolders and hidden files (names starting with `.`)
- Skips files whose extension is not in the mapping (they stay where they are)
- Never overwrites: if a file with the same name already exists in the destination, the new one is renamed to `name (1).ext`, `name (2).ext`, and so on
- Prints a colored log line for every moved file
- Shows a window with a progress bar, a timer and a completion message

---

## Categories and Generated Folders

| Folder          | Extensions                           |
| --------------- | ------------------------------------ |
| `images/`       | `.png` `.jpg` `.jpeg` `.gif` `.webp` |
| `videos/`       | `.mp4` `.mov`                        |
| `documents/`    | `.pdf` `.docx` `.txt`                |
| `spreadsheets/` | `.xlsx` `.csv`                       |
| `musics/`       | `.mp3` `.wav` `.m4a`                 |
| `pixel_art/`    | `.ase`                               |
| `fonts/`        | `.ttf`                               |
| `installers/`   | `.exe` `.msi`                        |
| `zip_folders/`  | `.zip`                               |

After running, your `Downloads` folder will look like this:

```
Downloads/
├── images/
├── videos/
├── documents/
├── spreadsheets/
├── musics/
├── pixel_art/
├── fonts/
├── installers/
└── zip_folders/
```

Folders are only created when there is at least one file of that category to move.

---

## Requirements

- Python 3.10 or newer
- [colorama](https://pypi.org/project/colorama/) (terminal colors)
- Tkinter (graphical window)
- [uv](https://docs.astral.sh/uv/) (recommended) or `pip`

Tkinter ships with Python on Windows and macOS (official python.org installer). On Linux you may need to install it:

```bash
# Debian / Ubuntu
sudo apt install python3-tk
```

Check that Tkinter is available:

```bash
python -c "import tkinter; print('ok')"
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/carlosfdsn/auto-file-organizer.git
cd auto-file-organizer
```

### With uv (recommended)

```bash
uv sync
```

This creates the virtual environment and installs the dependencies from `pyproject.toml` / `uv.lock`.

### With pip

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# Linux / macOS
source .venv/bin/activate

pip install colorama
```

---

## Usage

With uv:

```bash
uv run main.py
```

With pip (virtual environment activated):

```bash
python main.py
```

The script organizes the files found in `~/Downloads` (on Windows, `C:\Users\<your-user>\Downloads`). A window opens showing the progress; when it finishes it displays **"Operação concluída."** (operation completed) and stays open until you click the **✕** button.

---

## Safe testing

Before running it on your real folder, test with sample files:

1. Create a test folder with a few files (`.jpg`, `.pdf`, `.mp3`, etc.).
2. In `main.py`, temporarily change this line inside `DownloadOrganizer.__init__`:

   ```python
   self.downloads_dir = Path.home() / "Downloads"
   ```

   to, for example:

   ```python
   self.downloads_dir = Path.home() / "organizer-test"
   ```

3. Run the script and check the result.
4. Restore the original line when you are done.

---

## Example Output

Terminal log:

```
[MOVED] foto_ferias.jpg      -> images/
[MOVED] relatorio.pdf        -> documents/
[MOVED] playlist.mp3         -> musics/
[MOVED] setup.exe            -> installers/
[MOVED] planilha_vendas.xlsx -> spreadsheets/
```

Window:

```
● Auto Organizer File                          ✕
────────────────────────────────────────────────
Operação concluída.
Os arquivos foram organizados com sucesso.
Concluído em 0.04s
████████████████████████████████████████████████
```

(The window text is currently in Portuguese.)

---

## Project Structure

```
auto-file-organizer/
├── main.py            # Organizer logic and window
├── pyproject.toml     # Project metadata and dependencies
├── uv.lock            # Locked dependency versions
├── .python-version    # Python version used by uv
├── README.md          # English documentation
├── README.pt-BR.md    # Portuguese documentation
└── .gitignore
```

### Code structure (`main.py`)

```
main.py
├── class DownloadOrganizer
│   ├── __init__()         # Sets the Downloads folder, counters and the extension -> (category, color) mapping
│   ├── get_unique_path()  # Builds a free file name ("file (1).ext") to avoid overwriting
│   ├── log_move()         # Prints the log line for each moved file
│   └── organize()         # Walks the folder and moves each file to its category
├── UI (Tkinter)
│   ├── Borderless, centered window with a ✕ close button
│   ├── update_timer()      # Updates the timer shown in the window
│   └── animate_progress()  # Animates the progress bar
└── run_organizer()         # Runs the organizer in a separate thread and updates the window when done
```

---

## Implementation Details

- Paths handled with `pathlib.Path`
- Extension detected via `.suffix` and lowercased (so `.JPG` and `.jpg` are treated the same)
- Destination folders created with `mkdir(exist_ok=True)`
- Subfolders and hidden files skipped (`is_dir()` and names starting with `.`)
- Files moved with `shutil.move`
- Organizing runs in a `threading.Thread` so the window does not freeze

---

## Known Limitations

- Only extensions listed in the mapping are organized; others stay in place
- The progress bar is purely visual (it animates over time and does not reflect the number of files)
- No confirmation prompt, dry-run mode or undo
- The source folder is fixed (`~/Downloads`)
- The UI font is `Segoe UI` (Windows); other systems fall back to a default font
- The UI messages are in Portuguese only
- Files that are still being downloaded (for example partial `.zip` or `.mp4` files) may be moved before they finish

---

## License

Choose a license for the project (for example MIT) and add a `LICENSE` file to the repository.
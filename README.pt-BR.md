# Auto File Organizer

[🇺🇸 English](README.md) | 🇧🇷 Português

Ferramenta em Python que organiza automaticamente a pasta **Downloads**, movendo cada arquivo para uma subpasta de acordo com a sua extensão. Ao rodar, abre uma pequena janela (Tkinter) com barra de progresso e cronômetro, e imprime no terminal um log colorido de cada arquivo movido.

> ⚠️ **Atenção:** o script move arquivos de verdade, sem pedir confirmação e sem opção de desfazer. Teste primeiro em uma pasta de exemplo (veja [Testando com segurança](#testando-com-segurança)).

---

## Funcionalidades

- Detecta a extensão de cada arquivo e o move para a categoria correspondente
- Cria as pastas de destino automaticamente, caso não existam
- Ignora subpastas e arquivos ocultos (nomes que começam com `.`)
- Ignora arquivos com extensões que não estão no mapeamento (eles permanecem onde estão)
- Nunca sobrescreve: se já existir um arquivo com o mesmo nome no destino, o novo é renomeado para `nome (1).ext`, `nome (2).ext` e assim por diante
- Exibe no terminal um log colorido para cada arquivo movido
- Mostra uma janela com barra de progresso, cronômetro e mensagem de conclusão

---

## Categorias e Pastas Geradas

| Pasta           | Extensões                            |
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

Após a execução, a pasta `Downloads` ficará assim:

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

As pastas só são criadas quando existe ao menos um arquivo daquela categoria para mover.

---

## Pré-requisitos

- Python 3.10 ou superior
- [colorama](https://pypi.org/project/colorama/) (cores no terminal)
- Tkinter (janela gráfica)
- [uv](https://docs.astral.sh/uv/) (recomendado) ou `pip`

O Tkinter já vem com o Python no Windows e no macOS (instalador oficial do python.org). No Linux, talvez seja necessário instalá-lo:

```bash
# Debian / Ubuntu
sudo apt install python3-tk
```

Para conferir se o Tkinter está disponível:

```bash
python -c "import tkinter; print('ok')"
```

---

## Instalação

Clone o repositório:

```bash
git clone https://github.com/carlosfdsn/auto-file-organizer.git
cd auto-file-organizer
```

### Com uv (recomendado)

```bash
uv sync
```

Isso cria o ambiente virtual e instala as dependências do `pyproject.toml` / `uv.lock`.

### Com pip

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# Linux / macOS
source .venv/bin/activate

pip install colorama
```

---

## Como Usar

Com uv:

```bash
uv run main.py
```

Com pip (ambiente virtual ativado):

```bash
python main.py
```

O script organiza os arquivos encontrados em `~/Downloads` (no Windows, `C:\Users\<seu-usuario>\Downloads`). Uma janela abrirá mostrando o andamento; quando terminar, ela exibirá **"Operação concluída."** e permanecerá aberta até você clicar no **✕**.

---

## Testando com segurança

Antes de rodar na sua pasta real, teste com arquivos de exemplo:

1. Crie uma pasta de teste com alguns arquivos (`.jpg`, `.pdf`, `.mp3`, etc.).
2. Em `main.py`, troque temporariamente esta linha dentro de `DownloadOrganizer.__init__`:

   ```python
   self.downloads_dir = Path.home() / "Downloads"
   ```

   por, por exemplo:

   ```python
   self.downloads_dir = Path.home() / "teste-organizer"
   ```

3. Rode o script e confira o resultado.
4. Volte a linha ao valor original quando terminar.

---

## Exemplo de Saída

Log exibido no terminal:

```
[MOVED] foto_ferias.jpg      -> images/
[MOVED] relatorio.pdf        -> documents/
[MOVED] playlist.mp3         -> musics/
[MOVED] setup.exe            -> installers/
[MOVED] planilha_vendas.xlsx -> spreadsheets/
```

Na janela:

```
● Auto Organizer File                          ✕
────────────────────────────────────────────────
Operação concluída.
Os arquivos foram organizados com sucesso.
Concluído em 0.04s
████████████████████████████████████████████████
```

---

## Estrutura do Projeto

```
auto-file-organizer/
├── main.py            # Lógica do organizador e a janela
├── pyproject.toml     # Metadados e dependências do projeto
├── uv.lock            # Versões travadas das dependências
├── .python-version    # Versão do Python usada pelo uv
├── README.md          # Documentação em inglês
├── README.pt-BR.md    # Documentação em português
└── .gitignore
```

### Estrutura do código (`main.py`)

```
main.py
├── class DownloadOrganizer
│   ├── __init__()         # Define a pasta Downloads, os contadores e o mapeamento extensão -> (categoria, cor)
│   ├── get_unique_path()  # Gera um nome livre ("arquivo (1).ext") para evitar sobrescrita
│   ├── log_move()         # Imprime no terminal o log de cada arquivo movido
│   └── organize()         # Percorre a pasta e move cada arquivo para a categoria da sua extensão
├── Interface (Tkinter)
│   ├── Janela sem moldura, centralizada, com botão ✕ para fechar
│   ├── update_timer()      # Atualiza o cronômetro na janela
│   └── animate_progress()  # Anima a barra de progresso
└── run_organizer()         # Roda a organização em uma thread separada e atualiza a janela ao final
```

---

## Detalhes de Implementação

- Caminhos manipulados com `pathlib.Path`
- Extensão detectada via `.suffix` e convertida para minúsculas (então `.JPG` e `.jpg` são tratados igual)
- Pastas de destino criadas com `mkdir(exist_ok=True)`
- Subpastas e arquivos ocultos ignorados (`is_dir()` e nomes iniciados em `.`)
- Arquivos movidos com `shutil.move`
- A organização roda em uma `threading.Thread`, para a janela não congelar

---

## Limitações Conhecidas

- Só organiza extensões listadas no mapeamento; as demais permanecem na pasta
- A barra de progresso é apenas visual (anima com o tempo, não reflete a quantidade de arquivos)
- Não há confirmação prévia, modo de simulação (`--dry-run`) nem desfazer
- A pasta de origem é fixa (`~/Downloads`)
- A fonte da interface é `Segoe UI` (Windows); em outros sistemas o Tkinter usa uma fonte substituta
- Arquivos que ainda estão sendo baixados (por exemplo `.zip` ou `.mp4` incompletos) podem ser movidos antes de terminar

---

## Licença

Defina uma licença para o projeto (por exemplo MIT) e adicione o arquivo `LICENSE` ao repositório.
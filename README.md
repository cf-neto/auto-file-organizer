# Auto File Organizer

Ferramenta em Python para organizar automaticamente os arquivos da pasta **Downloads**, movendo cada arquivo para uma subpasta de acordo com sua extensão.

---

## Funcionalidades

- Detecta e move arquivos automaticamente por categoria
- Cria as pastas de destino caso não existam
- Ignora subpastas já existentes (evita loops)
- Exibe logs coloridos no terminal para cada arquivo movido
- Apresenta um resumo final com contagem por categoria e tempo de execução

---

## Estrutura de Pastas Gerada

Após a execução, a pasta `Downloads` ficará organizada da seguinte forma:

```
Downloads/
├── images/          # .png, .jpg, .jpeg, .gif, .webp
├── videos/          # .mp4, .mov
├── documents/       # .pdf, .docx, .txt
├── spreadsheets/    # .xlsx, .csv
├── musics/          # .mp3, .wav, .m4a
├── pixel_art/       # .ase
├── fonts/           # .ttf
├── installers/      # .exe, .msi
└── zip folders/     # .zip
```

---

## Categorias Suportadas

| Categoria    | Extensões                             |
|--------------|---------------------------------------|
| Imagens      | `.png` `.jpg` `.jpeg` `.gif` `.webp`  |
| Vídeos       | `.mp4` `.mov`                         |
| Documentos   | `.pdf` `.docx` `.txt`                 |
| Planilhas    | `.xlsx` `.csv`                        |
| Músicas      | `.mp3` `.wav` `.m4a`                  |
| Pixel Art    | `.ase`                                |
| Fontes       | `.ttf`                                |
| Instaladores | `.exe` `.msi`                         |
| Arquivos Zip | `.zip`                                |

---

## Pré-requisitos

- Python 3.6 ou superior
- Biblioteca [colorama](https://pypi.org/project/colorama/)

**Instalação das dependências:**

```bash
pip install colorama
```

---

## Como Usar

Clone o repositório:

```bash
git clone https://github.com/seu-usuario/downloads-organizer.git
cd downloads-organizer
```

Execute o script:

```bash
python organizer.py
```

O script irá organizar automaticamente os arquivos encontrados em `~/Downloads`.

---

## Exemplo de Saída

```
[MOVED] foto_ferias.jpg      -> images/
[MOVED] relatorio.pdf        -> documents/
[MOVED] playlist.mp3         -> musics/
[MOVED] setup.exe            -> installers/
[MOVED] planilha_vendas.xlsx -> spreadsheets/


[SUMMARY BY CATEGORY]
images: 3
documents: 5
musics: 2
installers: 1
spreadsheets: 2

[FINISHED] Execution completed in 0.042s
[FILES MOVED] 13
```

---

## Estrutura do Código

```
organizer.py
└── class DownloadOrganizer
    ├── __init__()       # Define os diretórios e contadores
    ├── create_folders() # Cria as pastas principais antecipadamente
    ├── log_move()       # Imprime o log de cada arquivo movido
    └── organize()       # Itera sobre os arquivos e os move por extensão
```

---

## Detalhes de Implementação

- Caminhos manipulados com `pathlib.Path`
- Extensão de cada arquivo detectada via `.suffix`
- Pastas de destino criadas automaticamente com `.mkdir(exist_ok=True)`
- Subpastas já existentes ignoradas via `file.is_dir()`

---
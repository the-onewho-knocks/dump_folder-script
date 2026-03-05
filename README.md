# dump_folder.py

A simple Python script that recursively scans a folder and dumps all code/text file contents into a single `.txt` file — useful for sharing codebases with AI tools, code reviews, or archiving.

---

## Usage

```bash
python dump_folder.py <folder_path> [output_file]
```

### Examples

```bash
# Output file auto-named as <folder_name>_dump.txt in current directory
python dump_folder.py "C:\A-Projects gng\Finance Simulation"

# Specify a custom output path
python dump_folder.py "C:\A-Projects gng\Finance Simulation" "C:\A-Projects gng\finance_dump.txt"
```

---

## Output Format

Each file is separated by a clear header:

```
# Code dump of: C:\A-Projects gng\Finance Simulation
================================================================================

## FILE: src/main.py
--------------------------------------------------------------------------------
<file contents>

## FILE: src/utils/helpers.py
--------------------------------------------------------------------------------
<file contents>
```

---

## Supported File Types

The script recognises 50+ extensions across:

| Category | Extensions |
|---|---|
| Python | `.py` `.pyw` `.pyi` |
| Web | `.html` `.css` `.js` `.ts` `.jsx` `.tsx` `.vue` |
| Systems | `.c` `.cpp` `.h` `.java` `.go` `.rs` `.cs` |
| Shell | `.sh` `.bash` `.ps1` `.bat` |
| Config | `.json` `.yaml` `.toml` `.ini` `.env` |
| Docs | `.md` `.txt` `.rst` |
| Database | `.sql` |
| Other | `.xml` `.csv` `.graphql` `.proto` and more |

Files with no extension but common names like `Makefile`, `Dockerfile`, `.gitignore` are also included.

---

## Skipped Automatically

The following are **always ignored** to keep the output clean:

- **Binary files** — images, videos, compiled files, etc.
- **`.git`**, **`.hg`**, **`.svn`** — version control internals
- **`node_modules`**, **`venv`**, **`.venv`**, **`env`** — dependency folders
- **`__pycache__`**, **`.mypy_cache`**, **`.pytest_cache`** — cache folders
- **`dist`**, **`build`**, **`.next`**, **`.nuxt`** — build output folders
- **`.idea`**, **`.vscode`** — editor config folders

---

## Requirements

- Python 3.6+
- No external dependencies — uses only the standard library

---

## Customisation

Open `dump_folder.py` and edit the sets at the top of the file:

```python
# Add or remove file extensions
TEXT_EXTENSIONS = {
    ".py", ".js", ".ts", ...
}

# Add or remove folders to skip
SKIP_DIRS = {
    "node_modules", ".git", ...
}
```

---

## Output File Location

The output `.txt` file is saved in whichever directory you run the command from, unless you specify a full output path.

```bash
# Saved to current directory
python dump_folder.py "C:\my_project"
# → .\my_project_dump.txt

# Saved to a specific location
python dump_folder.py "C:\my_project" "C:\my_project\dump.txt"
```

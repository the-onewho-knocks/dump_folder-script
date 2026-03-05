#!/usr/bin/env python3
"""
dump_folder.py
--------------
Recursively walks a folder and writes every text/code file's
contents into a single output .txt file.

Usage:
    python dump_folder.py <folder_path> [output_file]

Examples:
    python dump_folder.py ./my_project
    python dump_folder.py ./my_project output.txt
"""

import os
import sys
import argparse

# Extensions treated as text/code files.
# Add or remove entries to suit your project.
TEXT_EXTENSIONS = {
    # Web
    ".html", ".htm", ".css", ".scss", ".sass", ".less",
    ".js", ".jsx", ".ts", ".tsx", ".vue", ".svelte",
    # Python
    ".py", ".pyw", ".pyi",
    # Systems / compiled languages
    ".c", ".h", ".cpp", ".cc", ".cxx", ".hpp",
    ".cs", ".java", ".kt", ".kts", ".swift", ".go",
    ".rs", ".rb", ".php", ".pl", ".pm",
    # Shell / scripts
    ".sh", ".bash", ".zsh", ".fish", ".ps1", ".bat", ".cmd",
    # Data / config
    ".json", ".jsonc", ".yaml", ".yml", ".toml", ".ini",
    ".cfg", ".conf", ".env", ".properties",
    # Markup / docs
    ".md", ".markdown", ".rst", ".txt", ".tex",
    # Database
    ".sql",
    # Other
    ".xml", ".csv", ".tsv", ".graphql", ".proto",
    ".r", ".m", ".lua", ".ex", ".exs", ".erl", ".hs",
    ".dockerfile", ".makefile",
}

# Folders to always skip
SKIP_DIRS = {
    ".git", ".hg", ".svn",
    "__pycache__", ".mypy_cache", ".pytest_cache",
    "node_modules", ".venv", "venv", "env",
    ".idea", ".vscode",
    "dist", "build", ".next", ".nuxt",
}


def is_text_file(path: str) -> bool:
    """Return True if the file has a recognised text/code extension,
    OR has no extension but is likely a plain-text file (e.g. Makefile,
    Dockerfile, .gitignore)."""
    _, ext = os.path.splitext(path)
    if ext.lower() in TEXT_EXTENSIONS:
        return True
    # No extension → check the filename itself
    basename = os.path.basename(path).lower()
    no_ext_text_files = {
        "makefile", "dockerfile", "rakefile", "gemfile",
        "procfile", "vagrantfile", "jenkinsfile",
        ".gitignore", ".gitattributes", ".editorconfig",
        ".env", ".envrc", "license", "readme", "authors",
        "changelog", "contributing", "todo",
    }
    return basename in no_ext_text_files


def dump_folder(folder: str, output_file: str) -> None:
    folder = os.path.abspath(folder)

    if not os.path.isdir(folder):
        print(f"Error: '{folder}' is not a valid directory.")
        sys.exit(1)

    files_written = 0
    files_skipped = 0

    with open(output_file, "w", encoding="utf-8", errors="replace") as out:
        # Header
        out.write(f"# Code dump of: {folder}\n")
        out.write("=" * 80 + "\n\n")

        for root, dirs, files in os.walk(folder, topdown=True):
            # Prune directories we don't want to descend into
            dirs[:] = sorted(
                d for d in dirs
                if d not in SKIP_DIRS and not d.startswith(".")
            )

            for filename in sorted(files):
                filepath = os.path.join(root, filename)
                rel_path = os.path.relpath(filepath, folder)

                if not is_text_file(filepath):
                    files_skipped += 1
                    continue

                try:
                    with open(filepath, "r", encoding="utf-8", errors="replace") as f:
                        content = f.read()
                except (OSError, PermissionError) as e:
                    out.write(f"## FILE: {rel_path}\n")
                    out.write(f"[Could not read file: {e}]\n\n")
                    files_skipped += 1
                    continue

                # Write a clear separator and file header
                out.write(f"## FILE: {rel_path}\n")
                out.write("-" * 80 + "\n")
                out.write(content)
                if not content.endswith("\n"):
                    out.write("\n")
                out.write("\n")

                files_written += 1

    print(f"Done!")
    print(f"  Output file : {output_file}")
    print(f"  Files written  : {files_written}")
    print(f"  Files skipped  : {files_skipped} (binary / unrecognised types)")


def main():
    parser = argparse.ArgumentParser(
        description="Dump all code/text files in a folder into a single .txt file."
    )
    parser.add_argument("folder", help="Path to the source folder")
    parser.add_argument(
        "output",
        nargs="?",
        default=None,
        help="Output .txt file path (default: <folder_name>_dump.txt)",
    )
    args = parser.parse_args()

    folder = args.folder
    if args.output:
        output_file = args.output
    else:
        folder_name = os.path.basename(os.path.abspath(folder))
        output_file = f"{folder_name}_dump.txt"

    dump_folder(folder, output_file)


if __name__ == "__main__":
    main()

import os

OUTPUT_FILE = "STRUCTURE_TREE_Laptop_Main.md"
ROOT_DIR = "."   # 시작 폴더
EXCLUDE_DIRS = {".git", "__pycache__", ".ipynb_checkpoints"}
EXCLUDE_FILES = {".DS_Store", "Thumbs.db"}


def generate_folder_tree(start_path, prefix=""):
    lines = []

    try:
        entries = os.listdir(start_path)
    except PermissionError:
        return lines

    # 폴더와 파일을 분리 (폴더 먼저, 그 다음 파일 순으로 정렬해서 보여줌)
    dirs = sorted(
        [
            name for name in entries
            if os.path.isdir(os.path.join(start_path, name))
            and name not in EXCLUDE_DIRS
        ],
        key=lambda x: x.lower()
    )
    files = sorted(
        [
            name for name in entries
            if os.path.isfile(os.path.join(start_path, name))
            and name not in EXCLUDE_FILES
        ],
        key=lambda x: x.lower()
    )

    items = [(name, True) for name in dirs] + [(name, False) for name in files]

    for i, (name, is_dir) in enumerate(items):
        path = os.path.join(start_path, name)
        is_last = (i == len(items) - 1)
        connector = "└── " if is_last else "├── "
        lines.append(prefix + connector + name)

        if is_dir:
            extension = "    " if is_last else "│   "
            lines.extend(generate_folder_tree(path, prefix + extension))

    return lines


root_name = os.path.abspath(ROOT_DIR)
tree_lines = [os.path.basename(root_name) if os.path.basename(root_name) else root_name]
tree_lines += generate_folder_tree(ROOT_DIR)

with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    f.write("```text\n")
    f.write("\n".join(tree_lines))
    f.write("\n```")

print(f"Folder tree saved to: {OUTPUT_FILE}")
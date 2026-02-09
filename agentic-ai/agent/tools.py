import os
from config.settings import OUTPUT_DIR

os.makedirs(OUTPUT_DIR, exist_ok=True)


def _sanitize_filename(filename: str) -> str:
    filename = os.path.basename(filename)
    return filename.lower()


def _file_path(filename: str) -> str:
    filename = _sanitize_filename(filename)
    return os.path.join(OUTPUT_DIR, filename)


def read_file(filename: str) -> str:
    path = _file_path(filename)

    if not os.path.exists(path):
        return "File not found."

    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    except Exception as e:
        return f"Error reading file: {str(e)}"


def write_file(filename: str, content: str) -> str:
    path = _file_path(filename)

    try:
        file_existed = os.path.exists(path)

        with open(path, "a", encoding="utf-8") as f:
            f.write(content + "\n")

        if file_existed:
            return f"Appended to {os.path.basename(path)}"
        else:
            return f"Created and wrote to {os.path.basename(path)}"

    except Exception as e:
        return f"Error writing file: {str(e)}"


def search_file(filename: str, keyword: str) -> str:
    path = _file_path(filename)

    if not os.path.exists(path):
        return "File not found."

    matches = []

    try:
        with open(path, "r", encoding="utf-8") as f:
            for line in f:
                if keyword.lower() in line.lower():
                    matches.append(line.strip())
    except Exception as e:
        return f"Error searching file: {str(e)}"

    return "\n".join(matches) if matches else "No matches found."

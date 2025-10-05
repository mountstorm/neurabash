import os

def analyze_repo(path):
    if not os.path.exists(path):
        return f"Path '{path}' not found."

    file_count = 0
    total_lines = 0
    extensions = {}

    for root, _, files in os.walk(path):
        for f in files:
            if f.startswith('.'):
                continue
            file_count += 1
            ext = os.path.splitext(f)[1] or 'no_ext'
            extensions[ext] = extensions.get(ext, 0) + 1
            try:
                with open(os.path.join(root, f), 'r', encoding='utf-8') as file:
                    total_lines += sum(1 for _ in file)
            except:
                continue

    summary = f"Repo analysis for '{path}':\nFiles: {file_count}\nTotal lines: {total_lines}\nTop extensions: {sorted(extensions.items(), key=lambda x: x[1], reverse=True)[:5]}"
    return summary


def explain_file(file_path):
    if not os.path.exists(file_path):
        return f"File '{file_path}' not found."
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            lines = f.readlines()[:30]
        snippet = "".join(lines)
        return f"File: {file_path}\nPreview (first 30 lines):\n{snippet}"
    except Exception as e:
        return f"Error reading file: {e}"


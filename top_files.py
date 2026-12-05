import os
import glob


def count_lines(file_path):
    try:
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            return sum(1 for _ in f)
    except (PermissionError, OSError):
        print(f"Skipped (unreadable): {file_path}")
        return None


def top_py_files(directory):
    results = []
    for filename in glob.glob(os.path.join(directory, '**', '*.py'), recursive=True):
        lines = count_lines(filename)
        if lines is not None:
            results.append((filename, lines))

    results.sort(key=lambda x: x[1], reverse=True)
    for file_path, line_count in results[:5]:
        print(f"{file_path}: {line_count} lines")


if __name__ == "__main__":
    top_py_files('.')
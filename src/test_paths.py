from pathlib import Path

# 1. Point to a folder and check if it exists
folder = Path("sample_data")
print("Folder exists?", folder.exists())

# 2. Create a small sample file so you have something to read
folder.mkdir(exist_ok=True)
sample_file = folder / "hello.txt"
sample_file.write_text("UAV test note\n", encoding="utf-8")

# 3. Read it back and list files in the folder
print("File content:", sample_file.read_text(encoding="utf-8").strip())
files = list(folder.iterdir())
print("Files inside folder:", [f.name for f in files])
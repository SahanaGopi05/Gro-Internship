from pathlib import Path

folder = Path(".")

python_files = folder.glob("*.py")

for file in python_files:
    print("File name:", file.name)
    print("File size:", file.stat().st_size, "bytes")
    

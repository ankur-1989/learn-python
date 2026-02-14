from pathlib import Path

home = Path.home()
user_dirs = [p for p in home.iterdir() if p.is_dir()]

for d in user_dirs:
    print(d)


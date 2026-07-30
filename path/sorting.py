from pathlib import Path

home = Path.home()
for path in (home / 'Загрузки').iterdir():
    if path.suffix in ['.txt','.pdf', '.docx']:
        path.replace(home / 'Документы' / path.name)
from pathlib import Path

# content = Path('one.txt').read_text()
# Path('two.txt').write_text(f'{content}\n2')

script = Path(__file__)

# date = script.parent / 'data' / 'data.txt'
# print(date.read_text())

# log = script.parent / 'log'
# logtxt = log / 'log.txt'
# if not log.exists():
#     log.mkdir()
# if not logtxt.exists():
#     log.touch()
# logtxt.write_text('start')

paths = script.parent
for path in paths.iterdir():
    if path.is_dir():
        print(f'Folder name {path.name}')
    elif path.is_file() and path.suffix == '.txt':
        print(f'File name {path.name}, size {path.stat().st_size}')

# print(script)
# print(script.parent)
# print(script.name)
# print(script.stem)
# print(script.suffix)
# print(script.parts)
# print(script.is_dir())
# print(script.is_file())
# print(script.exists())
# print(script.stat())
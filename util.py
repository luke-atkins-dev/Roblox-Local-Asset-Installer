
from pathlib import Path

# this is here because pathlib.walk was implemented in Python 3.12

def walk(path):
    dirs = []
    files = []

    for p in path.iterdir():
        if p.is_dir():
            dirs.append(p.name)
        else:
            files.append(p.name)

    yield path, dirs, files

    for d in dirs:
        yield from walk(path / d)
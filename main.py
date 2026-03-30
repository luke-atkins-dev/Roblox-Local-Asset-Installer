
from sys import stdout
from shutil import copy
from os.path import getmtime
from pathlib import Path
from exceptions import RobloxNotInstalledError, InvalidSetupError
from os_access import get_os_access, OSAccess

CONTENT_FOLDER_NAME = "content"
PROJECT_DIR = Path(__file__).parent
ASSET_LOCATION = PROJECT_DIR / "assets"
IGNORE_LIST = PROJECT_DIR / "ignore.bokerfile"

def load_ignore_list() -> list[str]:
    ignore = []

    if not IGNORE_LIST.is_file():
        print("No ignore list found, running without ignore list")
        return ignore

    with IGNORE_LIST.open(mode='r') as file:
        for line in file:
            ignore.append(line.rstrip())

    return ignore

def get_current_studio_folder(os_access: OSAccess) -> Path:
    versions = os_access.get_version_path()

    if not versions.is_dir():
        raise RobloxNotInstalledError("Could not find the versions folder!")

    folders = [(versions / x) for x in versions.iterdir()]
    times = [(x, getmtime(x)) for x in folders if x.is_dir() and os_access.is_studio_folder(x)]

    if len(times) < 1:
        raise RobloxNotInstalledError("Studio is not installed")

    result = max(times, key=lambda x: x[1])
    
    if result:
        return result[0]
    else:
        raise RobloxNotInstalledError("Failed to find studio version")

def get_content_folder(os_access: OSAccess) -> Path:
    folder = get_current_studio_folder(os_access) / CONTENT_FOLDER_NAME
    if folder:
        return folder
    else:
        raise RobloxNotInstalledError("Could not find the content folder")

def recurse_dir(input: Path, output: Path, relative: Path=Path(), ignore: list[str]=[]):
    for path in (input / relative).iterdir():
        relative_path = (relative / path.name)
        if path.is_dir():
            dir = (output / relative_path)
            
            if not dir.is_dir():
                print(f'Created dir {str(relative_path)}')
                dir.mkdir(parents=False)

            recurse_dir(input, output, relative_path, ignore)
        elif path.is_file():
            file = (output / relative_path)

            if (file.suffix in ignore):
                print(f"Skipping {relative_path}")
                continue

            if file.is_file():
                print(f'Overwrote file {str(relative_path)}')
            else:
                print(f'Created file {str(relative_path)}')
            
            copy(path, file)

def main():
    if not ASSET_LOCATION.is_dir():
        raise InvalidSetupError("Assets folder is missing. Please create a folder called 'assets' within the project directory")
    
    print("Installing assets...")
    os_access = get_os_access()
    content_folder = get_content_folder(os_access)
    print(f'{content_folder=}')
    recurse_dir(ASSET_LOCATION, content_folder, ignore=load_ignore_list())
    print("Success")
    stdout.write("\nPress enter to continue...")
    input()

if __name__ == "__main__":
    main()

# from os import walk
# from platform import system as get_platform_name
# from msvcrt import getch
from sys import stdout
from shutil import copy
from os.path import getmtime
from pathlib import Path
from exceptions import RobloxNotInstalledError

from os_access import get_os_access, OSAccess
from util import walk

CONTENT_FOLDER_NAME = "content"

# def get_versions_path() -> Path:
#     os_type = get_platform_name()
#     path = VERSION_PATHS.get(os_type)
#     if path:
#         return path
#     else:
#         raise UnimplementedOSError(os_type)

# def is_folder_studio(full_path) -> bool:
#     full_path / "RobloxStudioBeta.exe"
#     return isfile(join(full_path, "RobloxStudioBeta.exe"))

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

def should_ignore_file(name):
    return '.py' in name

def get_content_folder(os_access: OSAccess) -> Path:
    folder = get_current_studio_folder(os_access) / CONTENT_FOLDER_NAME
    if folder:
        return folder
    else:
        raise RobloxNotInstalledError("Could not find the content folder")

def install_assets(assets: Path, output_folder: Path):
    ultra_root = None
    for root, dirs, files in walk(assets):
        if not ultra_root:
            ultra_root = root
        print(root, dirs, files)
        
        # part_count = len(ultra_root.parts)
        relative_dir = Path().joinpath(*dirs)
        # print(f'{relative_dir=}')
        
        mirror_folder = Path(output_folder / relative_dir)
        
        if not mirror_folder.is_dir():
            mirror_folder.mkdir(parents=True)
            print(f'Created dir {str(relative_dir)}')
        
        for file in files:
            if should_ignore_file(str(file)):
                continue

            file_mirror_path = mirror_folder / file

            src = root / file

            relative_file_name = (relative_dir / file).stem

            if file_mirror_path.is_file():
                print(f'created file {relative_file_name}')
            else:
                print(f'overwrote file {relative_file_name}')
            
            copy(src, file_mirror_path)

PROJECT_DIR = Path(__file__).parent
ASSET_LOCATION = PROJECT_DIR / "assets"

def main():
    print("Installing assets...")
    os_access = get_os_access()
    content_folder = get_content_folder(os_access)
    print(f'{content_folder=}')
    install_assets(ASSET_LOCATION, content_folder)
    print("Success")
    stdout.write("\nPress enter to continue...")
    input()

if __name__ == "__main__":
    main()
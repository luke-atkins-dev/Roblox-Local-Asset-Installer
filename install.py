
from os import walk
# from platform import system as get_platform_name
# from msvcrt import getch
from sys import stdout
# from shutil import copy
from os.path import getmtime
from pathlib import Path
from exceptions import RobloxNotInstalledError

from os_access import get_os_access, OSAccess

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
    times = [(x, getmtime(x)) for x in folders if x.is_dir() and OSAccess.is_studio_folder(x)]

    if len(times) < 1:
        raise RobloxNotInstalledError("Studio is not installed")

    result = max(times, key=lambda x: x[1])
    
    if result:
        return result[0]
    else:
        raise RobloxNotInstalledError("Failed to find studio version")

def should_ignore_file(name):
    return '.py' in name

def get_content_folder() -> Path:

    pass

def install_assets(assets: Path, content_folder: Path):
    ultra_root = None
    for root, _, files in walk(assets):
        if not ultra_root:
            ultra_root = root
        relative_dir = root.split(ultra_root)[1].split('\\')

        mirror_folder = Path(content_folder / relative_dir)
        
        if not isdir(mirror_folder):
            mkdir(mirror_folder)
            print(f'Created dir {join(*relative_dir)}')
        
        for file in files:
            if should_ignore_file(file):
                continue

            file_mirror_path = join(mirror_folder, file)

            src = join(root, file)

            if not isfile(file_mirror_path):
                print(f'created file {join(*relative_dir, file)}')
            else:
                print(f'overwrote file {join(*relative_dir, file)}')
            
            copy(src, file_mirror_path)

def main():
    print("Installing assets...")
    version = get_current_studio_version()
    content_folder = join(version, 'content')
    print(f'{content_folder=}')
    install_assets(ASSET_LOCATION, content_folder)
    print("Success")
    stdout.write("\nPress any key to continue...")
    getch()

if __name__ == "__main__":
    main()
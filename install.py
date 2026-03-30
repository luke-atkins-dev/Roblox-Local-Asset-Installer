
from os import getlogin, listdir, walk
from platform import system as get_platform_name
from msvcrt import getch
from sys import stdout
from shutil import copy
from os.path import getmtime
from pathlib import Path

VERSION_PATHS = {
    "Windows": Path("C:\Users\{0}\AppData\Local\Roblox\Versions"),
    "Linux": None,
    "Darwin": None
}

class UnimplementedOSError(Exception):
    def __init__(self, os_type: str) -> None:
        super(f"{os_type} is not a supported os. Please add a version path").__init__()
        self.os_type = os_type

def get_versions_path() -> Path:
    os_type = get_platform_name()
    return VERSION_PATHS.get(os_type)

def get_versions_folder():
    versions_folder = r'C:\Users\{0}\AppData\Local\Roblox\Versions'.format(getlogin())
    if isdir(versions_folder):
        return versions_folder
    else:
        raise FileNotFoundError("Could not find versions folder")

def is_folder_studio(full_path) -> bool:
    return isfile(join(full_path, "RobloxStudioBeta.exe"))

def get_current_studio_version():
    versions = get_versions_folder()
    folders = [join(versions, x) for x in listdir(versions)]
    times = [(x, getmtime(x)) for x in folders if isdir(x) and is_folder_studio(x)]

    if len(times) < 1:
        raise Exception("Studio is not installed")

    result = max(times, key=lambda x: x[1])
    
    if result:
        return result[0]
    else:
        raise Exception("Failed to find studio version")

def assets_are_installed() -> bool:
    version = get_current_studio_version()
    content_folder = join(version, 'content')

    assert isdir(content_folder)

    return False

def should_ignore_file(name):
    return '.py' in name

ASSET_LOCATION = dirname(realpath(__file__))
def install_assets(assets, content_folder):
    ultra_root = None
    for root, _, files in walk(assets):
        if not ultra_root:
            ultra_root = root
        relative_dir = root.split(ultra_root)[1].split('\\')

        mirror_folder = join(content_folder, *relative_dir)
        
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
                # print(f'creating file {join(*relative_dir, file)}')
        # print(mirror_folder)
        # print(root, dirs, files)




# def install_assets(src, dst_content_folder):
#     for fold in listdir(src):
#         src_asset_folder = join(src, fold)
#         if isdir(src_asset_folder):
#             dst_folder = join(dst_content_folder, fold)
#             if isdir(dst_folder):
#                 for f in listdir(src_asset_folder):
#                     asset_folder = join(src_asset_folder, f)
#                     for root, dirs, files in walk(asset_folder):
#                         for dir in dirs:
#                             try:
#                                 mkdir(join(dst_folder, f))
#                             except:
#                                 print(f, 'already exists, skipping...')

#                         for file in files:
#                             print(join(root, file), join(dst_folder, f, file), sep='\n')
#                             # copy(join(root, file), join(dst_folder, f, file))
#             else:
#                 print(f"{fold} is not a directory in the content folder")

def main():
    # print(ASSET_LOCATION)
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
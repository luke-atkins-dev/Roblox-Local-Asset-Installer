
from pathlib import Path
from exceptions import UnimplementedOSError
from abc import ABC, abstractmethod
# from os import getlogin
from getpass import getuser
from platform import system as get_os_type

class OSAccess(ABC):
    @abstractmethod
    def get_version_path() -> Path:
        pass
    @abstractmethod
    def is_studio_folder(folder: Path) -> bool:
        pass

class Windows(OSAccess):
    EXECUTABLE_NAME = "RobloxStudioBeta.exe"
    def get_version_path() -> Path:
        return Path(f"C:\\Users\\{getuser()}\\AppData\\Local\\Roblox\\Versions")
    def is_studio_folder(folder: Path) -> bool:
        return (folder / Windows.EXECUTABLE_NAME).is_file()

class Linux(OSAccess):
    pass
class macOS(OSAccess):
    pass

supported = {
    "Windows": Windows,
}

def get_os_access() -> OSAccess:
    os_type = get_os_type()
    access = supported.get(os_type)

    if access:
        return access
    else:
        raise UnimplementedOSError(os_type)
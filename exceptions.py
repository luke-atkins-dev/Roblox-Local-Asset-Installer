class UnimplementedOSError(Exception):
    def __init__(self, os_type: str) -> None:
        super(f"{os_type} is not a supported os. Please add a version path").__init__()
        self.os_type = os_type

class RobloxNotInstalledError(Exception):
    pass

class InvalidSetupError(Exception):
    pass
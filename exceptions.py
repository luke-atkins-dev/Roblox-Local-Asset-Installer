class UnimplementedOSError(Exception):
    def __init__(self, os_type: str) -> None:
        super().__init__(f"{os_type} is not a supported os. Please add support within the os access module")
        self.os_type = os_type

class RobloxNotInstalledError(Exception):
    pass

class InvalidSetupError(Exception):
    pass
from enum import Enum


class NadagStatusUnavailableReason(str, Enum):
    MISSING_NADAG_USER = "MISSING_NADAG_USER"
    NEVER_UPLOADED = "NEVER_UPLOADED"
    NOT_FOUND_OR_NO_ACCESS = "NOT_FOUND_OR_NO_ACCESS"

    def __str__(self) -> str:
        return str(self.value)

from enum import Enum


class NadagBacklogStatus(str, Enum):
    AWAITING_UPLOAD_CANDIDATES = "AWAITING_UPLOAD_CANDIDATES"
    CHANGED_SINCE_UPLOADED = "CHANGED_SINCE_UPLOADED"
    ERROR = "ERROR"
    NOT_UPLOADED = "NOT_UPLOADED"
    PENDING = "PENDING"
    UPLOADED = "UPLOADED"

    def __str__(self) -> str:
        return str(self.value)

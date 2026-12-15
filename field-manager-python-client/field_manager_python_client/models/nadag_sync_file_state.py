from enum import Enum


class NadagSyncFileState(str, Enum):
    NOT_SYNCED = "NOT_SYNCED"
    OUT_OF_DATE = "OUT_OF_DATE"
    PENDING_REMOVAL = "PENDING_REMOVAL"
    SYNCED = "SYNCED"

    def __str__(self) -> str:
        return str(self.value)

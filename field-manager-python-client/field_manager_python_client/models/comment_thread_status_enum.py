from enum import Enum


class CommentThreadStatusEnum(str, Enum):
    OPEN = "OPEN"
    RESOLVED = "RESOLVED"

    def __str__(self) -> str:
        return str(self.value)

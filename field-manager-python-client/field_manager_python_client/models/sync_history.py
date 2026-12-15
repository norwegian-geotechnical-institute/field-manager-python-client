from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.sync_command import SyncCommand


T = TypeVar("T", bound="SyncHistory")


@_attrs_define
class SyncHistory:
    """
    Attributes:
        project_id (UUID):
        commands (list[SyncCommand]):
    """

    project_id: UUID
    commands: list[SyncCommand]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        project_id = str(self.project_id)

        commands = []
        for commands_item_data in self.commands:
            commands_item = commands_item_data.to_dict()
            commands.append(commands_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "project_id": project_id,
                "commands": commands,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.sync_command import SyncCommand

        d = dict(src_dict)
        project_id = UUID(d.pop("project_id"))

        commands = []
        _commands = d.pop("commands")
        for commands_item_data in _commands:
            commands_item = SyncCommand.from_dict(commands_item_data)

            commands.append(commands_item)

        sync_history = cls(
            project_id=project_id,
            commands=commands,
        )

        sync_history.additional_properties = d
        return sync_history

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties

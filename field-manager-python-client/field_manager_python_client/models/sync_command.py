from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.sync_status import SyncStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.sync_file import SyncFile
    from ..models.sync_location import SyncLocation
    from ..models.sync_method import SyncMethod
    from ..models.sync_project import SyncProject


T = TypeVar("T", bound="SyncCommand")


@_attrs_define
class SyncCommand:
    """
    Attributes:
        sync_status (SyncStatus): Sync status

            (
                PENDING=Sync has not started yet,
                IN_PROGRESS=Sync is in progress,
                SUCCESS=Sync has completed successfully without errors,
                FAILED=Sync has completed with errors,
            )
        error_message (None | str):
        sync_command_id (UUID):
        sync_projects (list[SyncProject]):
        sync_locations (list[SyncLocation]):
        sync_methods (list[SyncMethod]):
        sync_files (list[SyncFile]):
        synced_at (datetime.datetime | None | Unset):
        error_data (Any | None | Unset):
    """

    sync_status: SyncStatus
    error_message: None | str
    sync_command_id: UUID
    sync_projects: list[SyncProject]
    sync_locations: list[SyncLocation]
    sync_methods: list[SyncMethod]
    sync_files: list[SyncFile]
    synced_at: datetime.datetime | None | Unset = UNSET
    error_data: Any | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        sync_status = self.sync_status.value

        error_message: None | str
        error_message = self.error_message

        sync_command_id = str(self.sync_command_id)

        sync_projects = []
        for sync_projects_item_data in self.sync_projects:
            sync_projects_item = sync_projects_item_data.to_dict()
            sync_projects.append(sync_projects_item)

        sync_locations = []
        for sync_locations_item_data in self.sync_locations:
            sync_locations_item = sync_locations_item_data.to_dict()
            sync_locations.append(sync_locations_item)

        sync_methods = []
        for sync_methods_item_data in self.sync_methods:
            sync_methods_item = sync_methods_item_data.to_dict()
            sync_methods.append(sync_methods_item)

        sync_files = []
        for sync_files_item_data in self.sync_files:
            sync_files_item = sync_files_item_data.to_dict()
            sync_files.append(sync_files_item)

        synced_at: None | str | Unset
        if isinstance(self.synced_at, Unset):
            synced_at = UNSET
        elif isinstance(self.synced_at, datetime.datetime):
            synced_at = self.synced_at.isoformat()
        else:
            synced_at = self.synced_at

        error_data: Any | None | Unset
        if isinstance(self.error_data, Unset):
            error_data = UNSET
        else:
            error_data = self.error_data

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "sync_status": sync_status,
                "error_message": error_message,
                "sync_command_id": sync_command_id,
                "sync_projects": sync_projects,
                "sync_locations": sync_locations,
                "sync_methods": sync_methods,
                "sync_files": sync_files,
            }
        )
        if synced_at is not UNSET:
            field_dict["synced_at"] = synced_at
        if error_data is not UNSET:
            field_dict["error_data"] = error_data

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.sync_file import SyncFile
        from ..models.sync_location import SyncLocation
        from ..models.sync_method import SyncMethod
        from ..models.sync_project import SyncProject

        d = dict(src_dict)
        sync_status = SyncStatus(d.pop("sync_status"))

        def _parse_error_message(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        error_message = _parse_error_message(d.pop("error_message"))

        sync_command_id = UUID(d.pop("sync_command_id"))

        sync_projects = []
        _sync_projects = d.pop("sync_projects")
        for sync_projects_item_data in _sync_projects:
            sync_projects_item = SyncProject.from_dict(sync_projects_item_data)

            sync_projects.append(sync_projects_item)

        sync_locations = []
        _sync_locations = d.pop("sync_locations")
        for sync_locations_item_data in _sync_locations:
            sync_locations_item = SyncLocation.from_dict(sync_locations_item_data)

            sync_locations.append(sync_locations_item)

        sync_methods = []
        _sync_methods = d.pop("sync_methods")
        for sync_methods_item_data in _sync_methods:
            sync_methods_item = SyncMethod.from_dict(sync_methods_item_data)

            sync_methods.append(sync_methods_item)

        sync_files = []
        _sync_files = d.pop("sync_files")
        for sync_files_item_data in _sync_files:
            sync_files_item = SyncFile.from_dict(sync_files_item_data)

            sync_files.append(sync_files_item)

        def _parse_synced_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                synced_at_type_0 = datetime.datetime.fromisoformat(data)

                return synced_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        synced_at = _parse_synced_at(d.pop("synced_at", UNSET))

        def _parse_error_data(data: object) -> Any | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Any | None | Unset, data)

        error_data = _parse_error_data(d.pop("error_data", UNSET))

        sync_command = cls(
            sync_status=sync_status,
            error_message=error_message,
            sync_command_id=sync_command_id,
            sync_projects=sync_projects,
            sync_locations=sync_locations,
            sync_methods=sync_methods,
            sync_files=sync_files,
            synced_at=synced_at,
            error_data=error_data,
        )

        sync_command.additional_properties = d
        return sync_command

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

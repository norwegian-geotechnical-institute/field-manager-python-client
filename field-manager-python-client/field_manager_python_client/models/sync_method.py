from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.sync_operation import SyncOperation
from ..models.sync_status import SyncStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="SyncMethod")


@_attrs_define
class SyncMethod:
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
        method_id (UUID):
        location_id (UUID):
        sync_operation (SyncOperation): The operation a sync attempt performs in NADAG

            (
                ADD=Create the object in NADAG,
                UPDATE=Update an object that already exists in NADAG,
                DELETE=Remove the object from NADAG,
            )
        synced_at (datetime.datetime | None | Unset):
        error_data (Any | None | Unset):
        name (None | str | Unset):
    """

    sync_status: SyncStatus
    error_message: None | str
    method_id: UUID
    location_id: UUID
    sync_operation: SyncOperation
    synced_at: datetime.datetime | None | Unset = UNSET
    error_data: Any | None | Unset = UNSET
    name: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        sync_status = self.sync_status.value

        error_message: None | str
        error_message = self.error_message

        method_id = str(self.method_id)

        location_id = str(self.location_id)

        sync_operation = self.sync_operation.value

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

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "sync_status": sync_status,
                "error_message": error_message,
                "method_id": method_id,
                "location_id": location_id,
                "sync_operation": sync_operation,
            }
        )
        if synced_at is not UNSET:
            field_dict["synced_at"] = synced_at
        if error_data is not UNSET:
            field_dict["error_data"] = error_data
        if name is not UNSET:
            field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        sync_status = SyncStatus(d.pop("sync_status"))

        def _parse_error_message(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        error_message = _parse_error_message(d.pop("error_message"))

        method_id = UUID(d.pop("method_id"))

        location_id = UUID(d.pop("location_id"))

        sync_operation = SyncOperation(d.pop("sync_operation"))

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

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        sync_method = cls(
            sync_status=sync_status,
            error_message=error_message,
            method_id=method_id,
            location_id=location_id,
            sync_operation=sync_operation,
            synced_at=synced_at,
            error_data=error_data,
            name=name,
        )

        sync_method.additional_properties = d
        return sync_method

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

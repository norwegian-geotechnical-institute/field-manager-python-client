from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.nadag_sync_file_state import NadagSyncFileState
from ..models.sync_status import SyncStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="NadagSyncFileStatus")


@_attrs_define
class NadagSyncFileStatus:
    """
    Attributes:
        file_id (UUID):
        name (str):
        updated_at (datetime.datetime):
        is_deleted (bool):
        sync_state (NadagSyncFileState):
        comment (None | str | Unset):
        version (None | str | Unset):
        report_date (datetime.date | None | Unset):
        size (int | None | Unset):
        created_by (None | str | Unset):
        last_synced_at (datetime.datetime | None | Unset): When the file was last successfully synced
        latest_sync_status (None | SyncStatus | Unset): Status of the latest sync attempt of the file
    """

    file_id: UUID
    name: str
    updated_at: datetime.datetime
    is_deleted: bool
    sync_state: NadagSyncFileState
    comment: None | str | Unset = UNSET
    version: None | str | Unset = UNSET
    report_date: datetime.date | None | Unset = UNSET
    size: int | None | Unset = UNSET
    created_by: None | str | Unset = UNSET
    last_synced_at: datetime.datetime | None | Unset = UNSET
    latest_sync_status: None | SyncStatus | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        file_id = str(self.file_id)

        name = self.name

        updated_at = self.updated_at.isoformat()

        is_deleted = self.is_deleted

        sync_state = self.sync_state.value

        comment: None | str | Unset
        if isinstance(self.comment, Unset):
            comment = UNSET
        else:
            comment = self.comment

        version: None | str | Unset
        if isinstance(self.version, Unset):
            version = UNSET
        else:
            version = self.version

        report_date: None | str | Unset
        if isinstance(self.report_date, Unset):
            report_date = UNSET
        elif isinstance(self.report_date, datetime.date):
            report_date = self.report_date.isoformat()
        else:
            report_date = self.report_date

        size: int | None | Unset
        if isinstance(self.size, Unset):
            size = UNSET
        else:
            size = self.size

        created_by: None | str | Unset
        if isinstance(self.created_by, Unset):
            created_by = UNSET
        else:
            created_by = self.created_by

        last_synced_at: None | str | Unset
        if isinstance(self.last_synced_at, Unset):
            last_synced_at = UNSET
        elif isinstance(self.last_synced_at, datetime.datetime):
            last_synced_at = self.last_synced_at.isoformat()
        else:
            last_synced_at = self.last_synced_at

        latest_sync_status: None | str | Unset
        if isinstance(self.latest_sync_status, Unset):
            latest_sync_status = UNSET
        elif isinstance(self.latest_sync_status, SyncStatus):
            latest_sync_status = self.latest_sync_status.value
        else:
            latest_sync_status = self.latest_sync_status

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "file_id": file_id,
                "name": name,
                "updated_at": updated_at,
                "is_deleted": is_deleted,
                "sync_state": sync_state,
            }
        )
        if comment is not UNSET:
            field_dict["comment"] = comment
        if version is not UNSET:
            field_dict["version"] = version
        if report_date is not UNSET:
            field_dict["report_date"] = report_date
        if size is not UNSET:
            field_dict["size"] = size
        if created_by is not UNSET:
            field_dict["created_by"] = created_by
        if last_synced_at is not UNSET:
            field_dict["last_synced_at"] = last_synced_at
        if latest_sync_status is not UNSET:
            field_dict["latest_sync_status"] = latest_sync_status

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        file_id = UUID(d.pop("file_id"))

        name = d.pop("name")

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        is_deleted = d.pop("is_deleted")

        sync_state = NadagSyncFileState(d.pop("sync_state"))

        def _parse_comment(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        comment = _parse_comment(d.pop("comment", UNSET))

        def _parse_version(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        version = _parse_version(d.pop("version", UNSET))

        def _parse_report_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                report_date_type_0 = datetime.date.fromisoformat(data)

                return report_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        report_date = _parse_report_date(d.pop("report_date", UNSET))

        def _parse_size(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        size = _parse_size(d.pop("size", UNSET))

        def _parse_created_by(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        created_by = _parse_created_by(d.pop("created_by", UNSET))

        def _parse_last_synced_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_synced_at_type_0 = datetime.datetime.fromisoformat(data)

                return last_synced_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_synced_at = _parse_last_synced_at(d.pop("last_synced_at", UNSET))

        def _parse_latest_sync_status(data: object) -> None | SyncStatus | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                latest_sync_status_type_0 = SyncStatus(data)

                return latest_sync_status_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SyncStatus | Unset, data)

        latest_sync_status = _parse_latest_sync_status(d.pop("latest_sync_status", UNSET))

        nadag_sync_file_status = cls(
            file_id=file_id,
            name=name,
            updated_at=updated_at,
            is_deleted=is_deleted,
            sync_state=sync_state,
            comment=comment,
            version=version,
            report_date=report_date,
            size=size,
            created_by=created_by,
            last_synced_at=last_synced_at,
            latest_sync_status=latest_sync_status,
        )

        nadag_sync_file_status.additional_properties = d
        return nadag_sync_file_status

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

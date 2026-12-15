from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.nadag_sync_file_status import NadagSyncFileStatus


T = TypeVar("T", bound="NadagSyncFilesStatus")


@_attrs_define
class NadagSyncFilesStatus:
    """
    Attributes:
        project_id (UUID):
        files (list[NadagSyncFileStatus] | Unset):
    """

    project_id: UUID
    files: list[NadagSyncFileStatus] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        project_id = str(self.project_id)

        files: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.files, Unset):
            files = []
            for files_item_data in self.files:
                files_item = files_item_data.to_dict()
                files.append(files_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "project_id": project_id,
            }
        )
        if files is not UNSET:
            field_dict["files"] = files

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.nadag_sync_file_status import NadagSyncFileStatus

        d = dict(src_dict)
        project_id = UUID(d.pop("project_id"))

        _files = d.pop("files", UNSET)
        files: list[NadagSyncFileStatus] | Unset = UNSET
        if _files is not UNSET:
            files = []
            for files_item_data in _files:
                files_item = NadagSyncFileStatus.from_dict(files_item_data)

                files.append(files_item)

        nadag_sync_files_status = cls(
            project_id=project_id,
            files=files,
        )

        nadag_sync_files_status.additional_properties = d
        return nadag_sync_files_status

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

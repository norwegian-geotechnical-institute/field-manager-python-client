from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.nadag_backlog_status import NadagBacklogStatus

T = TypeVar("T", bound="NadagBacklogItem")


@_attrs_define
class NadagBacklogItem:
    """
    Attributes:
        project_id (UUID):
        name (str):
        project_number (str):
        organization_name (str):
        status (NadagBacklogStatus):
        created_at (datetime.datetime):
        last_updated_at (datetime.datetime):
    """

    project_id: UUID
    name: str
    project_number: str
    organization_name: str
    status: NadagBacklogStatus
    created_at: datetime.datetime
    last_updated_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        project_id = str(self.project_id)

        name = self.name

        project_number = self.project_number

        organization_name = self.organization_name

        status = self.status.value

        created_at = self.created_at.isoformat()

        last_updated_at = self.last_updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "project_id": project_id,
                "name": name,
                "project_number": project_number,
                "organization_name": organization_name,
                "status": status,
                "created_at": created_at,
                "last_updated_at": last_updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        project_id = UUID(d.pop("project_id"))

        name = d.pop("name")

        project_number = d.pop("project_number")

        organization_name = d.pop("organization_name")

        status = NadagBacklogStatus(d.pop("status"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        last_updated_at = datetime.datetime.fromisoformat(d.pop("last_updated_at"))

        nadag_backlog_item = cls(
            project_id=project_id,
            name=name,
            project_number=project_number,
            organization_name=organization_name,
            status=status,
            created_at=created_at,
            last_updated_at=last_updated_at,
        )

        nadag_backlog_item.additional_properties = d
        return nadag_backlog_item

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

from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.nadag_status_unavailable_reason import NadagStatusUnavailableReason
from ..types import UNSET, Unset

T = TypeVar("T", bound="NadagProjectStatus")


@_attrs_define
class NadagProjectStatus:
    """Publishing status of the project in NADAG.

    When the status cannot be fetched from NADAG, publishing_status, errors and warnings are null and
    status_unavailable_reason says why.

        Attributes:
            project_id (UUID):
            publishing_status (None | str | Unset): Publishing status from NADAG, e.g. IKKE_PUBLISERBAR
            errors (int | None | Unset): Number of ERROR/FATAL diagnostics from NADAG's validation
            warnings (int | None | Unset): Number of WARNING diagnostics from NADAG's validation
            last_successful_upload_at (datetime.datetime | None | Unset): When the last successful upload to NADAG finished,
                from our own sync history
            status_unavailable_reason (NadagStatusUnavailableReason | None | Unset): Why publishing_status, errors and
                warnings could not be fetched from NADAG
    """

    project_id: UUID
    publishing_status: None | str | Unset = UNSET
    errors: int | None | Unset = UNSET
    warnings: int | None | Unset = UNSET
    last_successful_upload_at: datetime.datetime | None | Unset = UNSET
    status_unavailable_reason: NadagStatusUnavailableReason | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        project_id = str(self.project_id)

        publishing_status: None | str | Unset
        if isinstance(self.publishing_status, Unset):
            publishing_status = UNSET
        else:
            publishing_status = self.publishing_status

        errors: int | None | Unset
        if isinstance(self.errors, Unset):
            errors = UNSET
        else:
            errors = self.errors

        warnings: int | None | Unset
        if isinstance(self.warnings, Unset):
            warnings = UNSET
        else:
            warnings = self.warnings

        last_successful_upload_at: None | str | Unset
        if isinstance(self.last_successful_upload_at, Unset):
            last_successful_upload_at = UNSET
        elif isinstance(self.last_successful_upload_at, datetime.datetime):
            last_successful_upload_at = self.last_successful_upload_at.isoformat()
        else:
            last_successful_upload_at = self.last_successful_upload_at

        status_unavailable_reason: None | str | Unset
        if isinstance(self.status_unavailable_reason, Unset):
            status_unavailable_reason = UNSET
        elif isinstance(self.status_unavailable_reason, NadagStatusUnavailableReason):
            status_unavailable_reason = self.status_unavailable_reason.value
        else:
            status_unavailable_reason = self.status_unavailable_reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "project_id": project_id,
            }
        )
        if publishing_status is not UNSET:
            field_dict["publishing_status"] = publishing_status
        if errors is not UNSET:
            field_dict["errors"] = errors
        if warnings is not UNSET:
            field_dict["warnings"] = warnings
        if last_successful_upload_at is not UNSET:
            field_dict["last_successful_upload_at"] = last_successful_upload_at
        if status_unavailable_reason is not UNSET:
            field_dict["status_unavailable_reason"] = status_unavailable_reason

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        project_id = UUID(d.pop("project_id"))

        def _parse_publishing_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        publishing_status = _parse_publishing_status(d.pop("publishing_status", UNSET))

        def _parse_errors(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        errors = _parse_errors(d.pop("errors", UNSET))

        def _parse_warnings(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        warnings = _parse_warnings(d.pop("warnings", UNSET))

        def _parse_last_successful_upload_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_successful_upload_at_type_0 = datetime.datetime.fromisoformat(data)

                return last_successful_upload_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_successful_upload_at = _parse_last_successful_upload_at(d.pop("last_successful_upload_at", UNSET))

        def _parse_status_unavailable_reason(data: object) -> NadagStatusUnavailableReason | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                status_unavailable_reason_type_0 = NadagStatusUnavailableReason(data)

                return status_unavailable_reason_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(NadagStatusUnavailableReason | None | Unset, data)

        status_unavailable_reason = _parse_status_unavailable_reason(d.pop("status_unavailable_reason", UNSET))

        nadag_project_status = cls(
            project_id=project_id,
            publishing_status=publishing_status,
            errors=errors,
            warnings=warnings,
            last_successful_upload_at=last_successful_upload_at,
            status_unavailable_reason=status_unavailable_reason,
        )

        nadag_project_status.additional_properties = d
        return nadag_project_status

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

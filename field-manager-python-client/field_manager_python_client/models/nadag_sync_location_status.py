from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.nadag_sync_blocker import NadagSyncBlocker
    from ..models.nadag_sync_location_status_counts import NadagSyncLocationStatusCounts


T = TypeVar("T", bound="NadagSyncLocationStatus")


@_attrs_define
class NadagSyncLocationStatus:
    """
    Attributes:
        project_id (UUID):
        blockers (list[NadagSyncBlocker] | Unset):
        counts (NadagSyncLocationStatusCounts | None | Unset):
    """

    project_id: UUID
    blockers: list[NadagSyncBlocker] | Unset = UNSET
    counts: NadagSyncLocationStatusCounts | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.nadag_sync_location_status_counts import NadagSyncLocationStatusCounts

        project_id = str(self.project_id)

        blockers: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.blockers, Unset):
            blockers = []
            for blockers_item_data in self.blockers:
                blockers_item = blockers_item_data.to_dict()
                blockers.append(blockers_item)

        counts: dict[str, Any] | None | Unset
        if isinstance(self.counts, Unset):
            counts = UNSET
        elif isinstance(self.counts, NadagSyncLocationStatusCounts):
            counts = self.counts.to_dict()
        else:
            counts = self.counts

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "project_id": project_id,
            }
        )
        if blockers is not UNSET:
            field_dict["blockers"] = blockers
        if counts is not UNSET:
            field_dict["counts"] = counts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.nadag_sync_blocker import NadagSyncBlocker
        from ..models.nadag_sync_location_status_counts import NadagSyncLocationStatusCounts

        d = dict(src_dict)
        project_id = UUID(d.pop("project_id"))

        _blockers = d.pop("blockers", UNSET)
        blockers: list[NadagSyncBlocker] | Unset = UNSET
        if _blockers is not UNSET:
            blockers = []
            for blockers_item_data in _blockers:
                blockers_item = NadagSyncBlocker.from_dict(blockers_item_data)

                blockers.append(blockers_item)

        def _parse_counts(data: object) -> NadagSyncLocationStatusCounts | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                counts_type_0 = NadagSyncLocationStatusCounts.from_dict(data)

                return counts_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(NadagSyncLocationStatusCounts | None | Unset, data)

        counts = _parse_counts(d.pop("counts", UNSET))

        nadag_sync_location_status = cls(
            project_id=project_id,
            blockers=blockers,
            counts=counts,
        )

        nadag_sync_location_status.additional_properties = d
        return nadag_sync_location_status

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

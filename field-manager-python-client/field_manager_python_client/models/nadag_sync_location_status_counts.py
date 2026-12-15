from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="NadagSyncLocationStatusCounts")


@_attrs_define
class NadagSyncLocationStatusCounts:
    """
    Attributes:
        eligible_locations (int): Locations with at least one method with status not VOIDED
        eligible_methods (int): NADAG-supported methods with status not VOIDED
        synced_locations (int): Locations successfully synced
        synced_methods (int): Methods successfully synced
        ready_to_add_locations (int): Locations with APPROVED methods that have not synced successfully
        ready_to_add_methods (int): NADAG-supported APPROVED methods that have not synced successfully
        ready_to_update_locations (int): Successfully synced locations that has changed
        ready_to_update_methods (int): Successfully synced APPROVED methods that has changed
        ready_to_remove_locations (int): Successfully synced locations that are deleted or no longer have APPROVED
            methods
        ready_to_remove_methods (int): Synced methods that are deleted or no longer APPROVED
        not_ready_to_sync_locations (int): Location missing mandatory data (position, APPROVED methods, etc)
        not_ready_to_sync_methods (int): NADAG-supported methods with not APPROVED status
    """

    eligible_locations: int
    eligible_methods: int
    synced_locations: int
    synced_methods: int
    ready_to_add_locations: int
    ready_to_add_methods: int
    ready_to_update_locations: int
    ready_to_update_methods: int
    ready_to_remove_locations: int
    ready_to_remove_methods: int
    not_ready_to_sync_locations: int
    not_ready_to_sync_methods: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        eligible_locations = self.eligible_locations

        eligible_methods = self.eligible_methods

        synced_locations = self.synced_locations

        synced_methods = self.synced_methods

        ready_to_add_locations = self.ready_to_add_locations

        ready_to_add_methods = self.ready_to_add_methods

        ready_to_update_locations = self.ready_to_update_locations

        ready_to_update_methods = self.ready_to_update_methods

        ready_to_remove_locations = self.ready_to_remove_locations

        ready_to_remove_methods = self.ready_to_remove_methods

        not_ready_to_sync_locations = self.not_ready_to_sync_locations

        not_ready_to_sync_methods = self.not_ready_to_sync_methods

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "eligible_locations": eligible_locations,
                "eligible_methods": eligible_methods,
                "synced_locations": synced_locations,
                "synced_methods": synced_methods,
                "ready_to_add_locations": ready_to_add_locations,
                "ready_to_add_methods": ready_to_add_methods,
                "ready_to_update_locations": ready_to_update_locations,
                "ready_to_update_methods": ready_to_update_methods,
                "ready_to_remove_locations": ready_to_remove_locations,
                "ready_to_remove_methods": ready_to_remove_methods,
                "not_ready_to_sync_locations": not_ready_to_sync_locations,
                "not_ready_to_sync_methods": not_ready_to_sync_methods,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        eligible_locations = d.pop("eligible_locations")

        eligible_methods = d.pop("eligible_methods")

        synced_locations = d.pop("synced_locations")

        synced_methods = d.pop("synced_methods")

        ready_to_add_locations = d.pop("ready_to_add_locations")

        ready_to_add_methods = d.pop("ready_to_add_methods")

        ready_to_update_locations = d.pop("ready_to_update_locations")

        ready_to_update_methods = d.pop("ready_to_update_methods")

        ready_to_remove_locations = d.pop("ready_to_remove_locations")

        ready_to_remove_methods = d.pop("ready_to_remove_methods")

        not_ready_to_sync_locations = d.pop("not_ready_to_sync_locations")

        not_ready_to_sync_methods = d.pop("not_ready_to_sync_methods")

        nadag_sync_location_status_counts = cls(
            eligible_locations=eligible_locations,
            eligible_methods=eligible_methods,
            synced_locations=synced_locations,
            synced_methods=synced_methods,
            ready_to_add_locations=ready_to_add_locations,
            ready_to_add_methods=ready_to_add_methods,
            ready_to_update_locations=ready_to_update_locations,
            ready_to_update_methods=ready_to_update_methods,
            ready_to_remove_locations=ready_to_remove_locations,
            ready_to_remove_methods=ready_to_remove_methods,
            not_ready_to_sync_locations=not_ready_to_sync_locations,
            not_ready_to_sync_methods=not_ready_to_sync_methods,
        )

        nadag_sync_location_status_counts.additional_properties = d
        return nadag_sync_location_status_counts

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

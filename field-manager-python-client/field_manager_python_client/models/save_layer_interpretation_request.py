from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.layer_interval_create import LayerIntervalCreate


T = TypeVar("T", bound="SaveLayerInterpretationRequest")


@_attrs_define
class SaveLayerInterpretationRequest:
    """Request schema for saving layer interpretation.

    Attributes:
        intervals (list[LayerIntervalCreate]):
    """

    intervals: list[LayerIntervalCreate]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        intervals = []
        for intervals_item_data in self.intervals:
            intervals_item = intervals_item_data.to_dict()
            intervals.append(intervals_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "intervals": intervals,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.layer_interval_create import LayerIntervalCreate

        d = dict(src_dict)
        intervals = []
        _intervals = d.pop("intervals")
        for intervals_item_data in _intervals:
            intervals_item = LayerIntervalCreate.from_dict(intervals_item_data)

            intervals.append(intervals_item)

        save_layer_interpretation_request = cls(
            intervals=intervals,
        )

        save_layer_interpretation_request.additional_properties = d
        return save_layer_interpretation_request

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

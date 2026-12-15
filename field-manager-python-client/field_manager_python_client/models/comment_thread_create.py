from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CommentThreadCreate")


@_attrs_define
class CommentThreadCreate:
    """
    Attributes:
        text (str):
        name (None | str | Unset):
        layer_group_location_association_id (None | Unset | UUID):
        anchor_depth (float | None | Unset):
    """

    text: str
    name: None | str | Unset = UNSET
    layer_group_location_association_id: None | Unset | UUID = UNSET
    anchor_depth: float | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        text = self.text

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        layer_group_location_association_id: None | str | Unset
        if isinstance(self.layer_group_location_association_id, Unset):
            layer_group_location_association_id = UNSET
        elif isinstance(self.layer_group_location_association_id, UUID):
            layer_group_location_association_id = str(self.layer_group_location_association_id)
        else:
            layer_group_location_association_id = self.layer_group_location_association_id

        anchor_depth: float | None | Unset
        if isinstance(self.anchor_depth, Unset):
            anchor_depth = UNSET
        else:
            anchor_depth = self.anchor_depth

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "text": text,
            }
        )
        if name is not UNSET:
            field_dict["name"] = name
        if layer_group_location_association_id is not UNSET:
            field_dict["layer_group_location_association_id"] = layer_group_location_association_id
        if anchor_depth is not UNSET:
            field_dict["anchor_depth"] = anchor_depth

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        text = d.pop("text")

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_layer_group_location_association_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                layer_group_location_association_id_type_0 = UUID(data)

                return layer_group_location_association_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        layer_group_location_association_id = _parse_layer_group_location_association_id(
            d.pop("layer_group_location_association_id", UNSET)
        )

        def _parse_anchor_depth(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        anchor_depth = _parse_anchor_depth(d.pop("anchor_depth", UNSET))

        comment_thread_create = cls(
            text=text,
            name=name,
            layer_group_location_association_id=layer_group_location_association_id,
            anchor_depth=anchor_depth,
        )

        comment_thread_create.additional_properties = d
        return comment_thread_create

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

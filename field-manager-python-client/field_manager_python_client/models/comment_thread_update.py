from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.comment_thread_status_enum import CommentThreadStatusEnum
from ..types import UNSET, Unset

T = TypeVar("T", bound="CommentThreadUpdate")


@_attrs_define
class CommentThreadUpdate:
    """
    Attributes:
        name (None | str | Unset):
        anchor_depth (float | None | Unset):
        status (CommentThreadStatusEnum | None | Unset):
    """

    name: None | str | Unset = UNSET
    anchor_depth: float | None | Unset = UNSET
    status: CommentThreadStatusEnum | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        anchor_depth: float | None | Unset
        if isinstance(self.anchor_depth, Unset):
            anchor_depth = UNSET
        else:
            anchor_depth = self.anchor_depth

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        elif isinstance(self.status, CommentThreadStatusEnum):
            status = self.status.value
        else:
            status = self.status

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if anchor_depth is not UNSET:
            field_dict["anchor_depth"] = anchor_depth
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_anchor_depth(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        anchor_depth = _parse_anchor_depth(d.pop("anchor_depth", UNSET))

        def _parse_status(data: object) -> CommentThreadStatusEnum | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                status_type_0 = CommentThreadStatusEnum(data)

                return status_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CommentThreadStatusEnum | None | Unset, data)

        status = _parse_status(d.pop("status", UNSET))

        comment_thread_update = cls(
            name=name,
            anchor_depth=anchor_depth,
            status=status,
        )

        comment_thread_update.additional_properties = d
        return comment_thread_update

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

from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.comment_thread_status_enum import CommentThreadStatusEnum

if TYPE_CHECKING:
    from ..models.comment import Comment


T = TypeVar("T", bound="CommentThread")


@_attrs_define
class CommentThread:
    """
    Attributes:
        comment_thread_id (UUID):
        location_id (UUID):
        layer_group_location_association_id (None | UUID):
        layer_group_id (None | UUID):
        layer_group_name (None | str):
        anchor_depth (float | None):
        name (None | str):
        status (CommentThreadStatusEnum):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        created_by (UUID):
        updated_by (None | UUID):
        resolved_at (datetime.datetime | None):
        resolved_by (None | UUID):
        comments (list[Comment]):
    """

    comment_thread_id: UUID
    location_id: UUID
    layer_group_location_association_id: None | UUID
    layer_group_id: None | UUID
    layer_group_name: None | str
    anchor_depth: float | None
    name: None | str
    status: CommentThreadStatusEnum
    created_at: datetime.datetime
    updated_at: datetime.datetime
    created_by: UUID
    updated_by: None | UUID
    resolved_at: datetime.datetime | None
    resolved_by: None | UUID
    comments: list[Comment]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        comment_thread_id = str(self.comment_thread_id)

        location_id = str(self.location_id)

        layer_group_location_association_id: None | str
        if isinstance(self.layer_group_location_association_id, UUID):
            layer_group_location_association_id = str(self.layer_group_location_association_id)
        else:
            layer_group_location_association_id = self.layer_group_location_association_id

        layer_group_id: None | str
        if isinstance(self.layer_group_id, UUID):
            layer_group_id = str(self.layer_group_id)
        else:
            layer_group_id = self.layer_group_id

        layer_group_name: None | str
        layer_group_name = self.layer_group_name

        anchor_depth: float | None
        anchor_depth = self.anchor_depth

        name: None | str
        name = self.name

        status = self.status.value

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        created_by = str(self.created_by)

        updated_by: None | str
        if isinstance(self.updated_by, UUID):
            updated_by = str(self.updated_by)
        else:
            updated_by = self.updated_by

        resolved_at: None | str
        if isinstance(self.resolved_at, datetime.datetime):
            resolved_at = self.resolved_at.isoformat()
        else:
            resolved_at = self.resolved_at

        resolved_by: None | str
        if isinstance(self.resolved_by, UUID):
            resolved_by = str(self.resolved_by)
        else:
            resolved_by = self.resolved_by

        comments = []
        for comments_item_data in self.comments:
            comments_item = comments_item_data.to_dict()
            comments.append(comments_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "comment_thread_id": comment_thread_id,
                "location_id": location_id,
                "layer_group_location_association_id": layer_group_location_association_id,
                "layer_group_id": layer_group_id,
                "layer_group_name": layer_group_name,
                "anchor_depth": anchor_depth,
                "name": name,
                "status": status,
                "created_at": created_at,
                "updated_at": updated_at,
                "created_by": created_by,
                "updated_by": updated_by,
                "resolved_at": resolved_at,
                "resolved_by": resolved_by,
                "comments": comments,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.comment import Comment

        d = dict(src_dict)
        comment_thread_id = UUID(d.pop("comment_thread_id"))

        location_id = UUID(d.pop("location_id"))

        def _parse_layer_group_location_association_id(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                layer_group_location_association_id_type_0 = UUID(data)

                return layer_group_location_association_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        layer_group_location_association_id = _parse_layer_group_location_association_id(
            d.pop("layer_group_location_association_id")
        )

        def _parse_layer_group_id(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                layer_group_id_type_0 = UUID(data)

                return layer_group_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        layer_group_id = _parse_layer_group_id(d.pop("layer_group_id"))

        def _parse_layer_group_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        layer_group_name = _parse_layer_group_name(d.pop("layer_group_name"))

        def _parse_anchor_depth(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        anchor_depth = _parse_anchor_depth(d.pop("anchor_depth"))

        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))

        status = CommentThreadStatusEnum(d.pop("status"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        created_by = UUID(d.pop("created_by"))

        def _parse_updated_by(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_by_type_0 = UUID(data)

                return updated_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        updated_by = _parse_updated_by(d.pop("updated_by"))

        def _parse_resolved_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                resolved_at_type_0 = datetime.datetime.fromisoformat(data)

                return resolved_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        resolved_at = _parse_resolved_at(d.pop("resolved_at"))

        def _parse_resolved_by(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                resolved_by_type_0 = UUID(data)

                return resolved_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        resolved_by = _parse_resolved_by(d.pop("resolved_by"))

        comments = []
        _comments = d.pop("comments")
        for comments_item_data in _comments:
            comments_item = Comment.from_dict(comments_item_data)

            comments.append(comments_item)

        comment_thread = cls(
            comment_thread_id=comment_thread_id,
            location_id=location_id,
            layer_group_location_association_id=layer_group_location_association_id,
            layer_group_id=layer_group_id,
            layer_group_name=layer_group_name,
            anchor_depth=anchor_depth,
            name=name,
            status=status,
            created_at=created_at,
            updated_at=updated_at,
            created_by=created_by,
            updated_by=updated_by,
            resolved_at=resolved_at,
            resolved_by=resolved_by,
            comments=comments,
        )

        comment_thread.additional_properties = d
        return comment_thread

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

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.plot_standard import PlotStandard
from ..types import UNSET, Unset

T = TypeVar("T", bound="StopCodeAnnotation")


@_attrs_define
class StopCodeAnnotation:
    """Data needed to draw a standard-specific stop-code annotation.

    ``stop_depth`` is the final sounding depth. ``bedrock_depth`` is the
    interpreted start of bedrock when that differs from the final depth, such
    as for SGF code 95 after drilling into presumed bedrock.

        Attributes:
            standard (PlotStandard):
            stop_code (int):
            stop_depth (float):
            bedrock_depth (float | None | Unset):
    """

    standard: PlotStandard
    stop_code: int
    stop_depth: float
    bedrock_depth: float | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        standard = self.standard.value

        stop_code = self.stop_code

        stop_depth = self.stop_depth

        bedrock_depth: float | None | Unset
        if isinstance(self.bedrock_depth, Unset):
            bedrock_depth = UNSET
        else:
            bedrock_depth = self.bedrock_depth

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "standard": standard,
                "stop_code": stop_code,
                "stop_depth": stop_depth,
            }
        )
        if bedrock_depth is not UNSET:
            field_dict["bedrock_depth"] = bedrock_depth

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        standard = PlotStandard(d.pop("standard"))

        stop_code = d.pop("stop_code")

        stop_depth = d.pop("stop_depth")

        def _parse_bedrock_depth(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        bedrock_depth = _parse_bedrock_depth(d.pop("bedrock_depth", UNSET))

        stop_code_annotation = cls(
            standard=standard,
            stop_code=stop_code,
            stop_depth=stop_depth,
            bedrock_depth=bedrock_depth,
        )

        stop_code_annotation.additional_properties = d
        return stop_code_annotation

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

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.piezometer_type import PiezometerType
from ..models.transformation_type import TransformationType
from ..types import UNSET, Unset

T = TypeVar("T", bound="PizeometerUnits")


@_attrs_define
class PizeometerUnits:
    """
    Attributes:
        type_ (None | PiezometerType | Unset):
        transformation (None | TransformationType | Unset):
        units (list[None | str] | Unset):
        default_unit (None | str | Unset):
    """

    type_: None | PiezometerType | Unset = UNSET
    transformation: None | TransformationType | Unset = UNSET
    units: list[None | str] | Unset = UNSET
    default_unit: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_: None | str | Unset
        if isinstance(self.type_, Unset):
            type_ = UNSET
        elif isinstance(self.type_, PiezometerType):
            type_ = self.type_.value
        else:
            type_ = self.type_

        transformation: None | str | Unset
        if isinstance(self.transformation, Unset):
            transformation = UNSET
        elif isinstance(self.transformation, TransformationType):
            transformation = self.transformation.value
        else:
            transformation = self.transformation

        units: list[None | str] | Unset = UNSET
        if not isinstance(self.units, Unset):
            units = []
            for units_item_data in self.units:
                units_item: None | str
                units_item = units_item_data
                units.append(units_item)

        default_unit: None | str | Unset
        if isinstance(self.default_unit, Unset):
            default_unit = UNSET
        else:
            default_unit = self.default_unit

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if type_ is not UNSET:
            field_dict["type"] = type_
        if transformation is not UNSET:
            field_dict["transformation"] = transformation
        if units is not UNSET:
            field_dict["units"] = units
        if default_unit is not UNSET:
            field_dict["default_unit"] = default_unit

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_type_(data: object) -> None | PiezometerType | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                type_type_0 = PiezometerType(data)

                return type_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PiezometerType | Unset, data)

        type_ = _parse_type_(d.pop("type", UNSET))

        def _parse_transformation(data: object) -> None | TransformationType | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                transformation_type_0 = TransformationType(data)

                return transformation_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TransformationType | Unset, data)

        transformation = _parse_transformation(d.pop("transformation", UNSET))

        _units = d.pop("units", UNSET)
        units: list[None | str] | Unset = UNSET
        if _units is not UNSET:
            units = []
            for units_item_data in _units:

                def _parse_units_item(data: object) -> None | str:
                    if data is None:
                        return data
                    return cast(None | str, data)

                units_item = _parse_units_item(units_item_data)

                units.append(units_item)

        def _parse_default_unit(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        default_unit = _parse_default_unit(d.pop("default_unit", UNSET))

        pizeometer_units = cls(
            type_=type_,
            transformation=transformation,
            units=units,
            default_unit=default_unit,
        )

        pizeometer_units.additional_properties = d
        return pizeometer_units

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

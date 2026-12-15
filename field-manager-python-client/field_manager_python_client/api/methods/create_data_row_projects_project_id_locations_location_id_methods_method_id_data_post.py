from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.method_cpt_data import MethodCPTData
from ...models.method_cpt_data_create import MethodCPTDataCreate
from ...models.method_dp_data import MethodDPData
from ...models.method_dp_data_create import MethodDPDataCreate
from ...models.method_dt_data import MethodDTData
from ...models.method_dt_data_create import MethodDTDataCreate
from ...models.method_pz_data import MethodPZData
from ...models.method_pz_data_create import MethodPZDataCreate
from ...models.method_rcd_data import MethodRCDData
from ...models.method_rcd_data_create import MethodRCDDataCreate
from ...models.method_rp_data import MethodRPData
from ...models.method_rp_data_create import MethodRPDataCreate
from ...models.method_slb_data import MethodSLBData
from ...models.method_slb_data_create import MethodSLBDataCreate
from ...models.method_srs_data import MethodSRSData
from ...models.method_srs_data_create import MethodSRSDataCreate
from ...models.method_ss_data import MethodSSData
from ...models.method_ss_data_create import MethodSSDataCreate
from ...models.method_sti_data import MethodSTIData
from ...models.method_sti_data_create import MethodSTIDataCreate
from ...models.method_svt_data import MethodSVTData
from ...models.method_svt_data_create import MethodSVTDataCreate
from ...models.method_tot_data import MethodTOTData
from ...models.method_tot_data_create import MethodTOTDataCreate
from ...models.method_tr_data import MethodTRData
from ...models.method_tr_data_create import MethodTRDataCreate
from ...models.method_wst_data import MethodWSTData
from ...models.method_wst_data_create import MethodWSTDataCreate
from ...types import Response


def _get_kwargs(
    project_id: UUID,
    location_id: UUID,
    method_id: UUID,
    *,
    body: MethodCPTDataCreate
    | MethodDPDataCreate
    | MethodDTDataCreate
    | MethodPZDataCreate
    | MethodRCDDataCreate
    | MethodRPDataCreate
    | MethodSLBDataCreate
    | MethodSRSDataCreate
    | MethodSSDataCreate
    | MethodSTIDataCreate
    | MethodSVTDataCreate
    | MethodTOTDataCreate
    | MethodTRDataCreate
    | MethodWSTDataCreate,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/projects/{project_id}/locations/{location_id}/methods/{method_id}/data".format(
            project_id=quote(str(project_id), safe=""),
            location_id=quote(str(location_id), safe=""),
            method_id=quote(str(method_id), safe=""),
        ),
    }

    if isinstance(body, MethodCPTDataCreate):
        _kwargs["json"] = body.to_dict()
    elif isinstance(body, MethodDPDataCreate):
        _kwargs["json"] = body.to_dict()
    elif isinstance(body, MethodDTDataCreate):
        _kwargs["json"] = body.to_dict()
    elif isinstance(body, MethodPZDataCreate):
        _kwargs["json"] = body.to_dict()
    elif isinstance(body, MethodRCDDataCreate):
        _kwargs["json"] = body.to_dict()
    elif isinstance(body, MethodRPDataCreate):
        _kwargs["json"] = body.to_dict()
    elif isinstance(body, MethodSLBDataCreate):
        _kwargs["json"] = body.to_dict()
    elif isinstance(body, MethodSRSDataCreate):
        _kwargs["json"] = body.to_dict()
    elif isinstance(body, MethodSSDataCreate):
        _kwargs["json"] = body.to_dict()
    elif isinstance(body, MethodSTIDataCreate):
        _kwargs["json"] = body.to_dict()
    elif isinstance(body, MethodSVTDataCreate):
        _kwargs["json"] = body.to_dict()
    elif isinstance(body, MethodTOTDataCreate):
        _kwargs["json"] = body.to_dict()
    elif isinstance(body, MethodTRDataCreate):
        _kwargs["json"] = body.to_dict()
    else:
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    HTTPValidationError
    | MethodCPTData
    | MethodDPData
    | MethodDTData
    | MethodPZData
    | MethodRCDData
    | MethodRPData
    | MethodSLBData
    | MethodSRSData
    | MethodSSData
    | MethodSTIData
    | MethodSVTData
    | MethodTOTData
    | MethodTRData
    | MethodWSTData
    | None
):
    if response.status_code == 201:

        def _parse_response_201(
            data: object,
        ) -> (
            MethodCPTData
            | MethodDPData
            | MethodDTData
            | MethodPZData
            | MethodRCDData
            | MethodRPData
            | MethodSLBData
            | MethodSRSData
            | MethodSSData
            | MethodSTIData
            | MethodSVTData
            | MethodTOTData
            | MethodTRData
            | MethodWSTData
        ):
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                response_201_type_0 = MethodCPTData.from_dict(data)

                return response_201_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                response_201_type_1 = MethodDPData.from_dict(data)

                return response_201_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                response_201_type_2 = MethodDTData.from_dict(data)

                return response_201_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                response_201_type_3 = MethodPZData.from_dict(data)

                return response_201_type_3
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                response_201_type_4 = MethodRCDData.from_dict(data)

                return response_201_type_4
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                response_201_type_5 = MethodRPData.from_dict(data)

                return response_201_type_5
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                response_201_type_6 = MethodSLBData.from_dict(data)

                return response_201_type_6
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                response_201_type_7 = MethodSSData.from_dict(data)

                return response_201_type_7
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                response_201_type_8 = MethodSTIData.from_dict(data)

                return response_201_type_8
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                response_201_type_9 = MethodSRSData.from_dict(data)

                return response_201_type_9
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                response_201_type_10 = MethodSVTData.from_dict(data)

                return response_201_type_10
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                response_201_type_11 = MethodTOTData.from_dict(data)

                return response_201_type_11
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                response_201_type_12 = MethodTRData.from_dict(data)

                return response_201_type_12
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            response_201_type_13 = MethodWSTData.from_dict(data)

            return response_201_type_13

        response_201 = _parse_response_201(response.json())

        return response_201

    if response.status_code == 422:
        response_422 = HTTPValidationError.from_dict(response.json())

        return response_422

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    HTTPValidationError
    | MethodCPTData
    | MethodDPData
    | MethodDTData
    | MethodPZData
    | MethodRCDData
    | MethodRPData
    | MethodSLBData
    | MethodSRSData
    | MethodSSData
    | MethodSTIData
    | MethodSVTData
    | MethodTOTData
    | MethodTRData
    | MethodWSTData
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    project_id: UUID,
    location_id: UUID,
    method_id: UUID,
    *,
    client: AuthenticatedClient,
    body: MethodCPTDataCreate
    | MethodDPDataCreate
    | MethodDTDataCreate
    | MethodPZDataCreate
    | MethodRCDDataCreate
    | MethodRPDataCreate
    | MethodSLBDataCreate
    | MethodSRSDataCreate
    | MethodSSDataCreate
    | MethodSTIDataCreate
    | MethodSVTDataCreate
    | MethodTOTDataCreate
    | MethodTRDataCreate
    | MethodWSTDataCreate,
) -> Response[
    HTTPValidationError
    | MethodCPTData
    | MethodDPData
    | MethodDTData
    | MethodPZData
    | MethodRCDData
    | MethodRPData
    | MethodSLBData
    | MethodSRSData
    | MethodSSData
    | MethodSTIData
    | MethodSVTData
    | MethodTOTData
    | MethodTRData
    | MethodWSTData
]:
    """Create Data Row

     Create a new data row for a method

    Args:
        project_id (UUID):
        location_id (UUID):
        method_id (UUID):
        body (MethodCPTDataCreate | MethodDPDataCreate | MethodDTDataCreate | MethodPZDataCreate |
            MethodRCDDataCreate | MethodRPDataCreate | MethodSLBDataCreate | MethodSRSDataCreate |
            MethodSSDataCreate | MethodSTIDataCreate | MethodSVTDataCreate | MethodTOTDataCreate |
            MethodTRDataCreate | MethodWSTDataCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | MethodCPTData | MethodDPData | MethodDTData | MethodPZData | MethodRCDData | MethodRPData | MethodSLBData | MethodSRSData | MethodSSData | MethodSTIData | MethodSVTData | MethodTOTData | MethodTRData | MethodWSTData]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        location_id=location_id,
        method_id=method_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    project_id: UUID,
    location_id: UUID,
    method_id: UUID,
    *,
    client: AuthenticatedClient,
    body: MethodCPTDataCreate
    | MethodDPDataCreate
    | MethodDTDataCreate
    | MethodPZDataCreate
    | MethodRCDDataCreate
    | MethodRPDataCreate
    | MethodSLBDataCreate
    | MethodSRSDataCreate
    | MethodSSDataCreate
    | MethodSTIDataCreate
    | MethodSVTDataCreate
    | MethodTOTDataCreate
    | MethodTRDataCreate
    | MethodWSTDataCreate,
) -> (
    HTTPValidationError
    | MethodCPTData
    | MethodDPData
    | MethodDTData
    | MethodPZData
    | MethodRCDData
    | MethodRPData
    | MethodSLBData
    | MethodSRSData
    | MethodSSData
    | MethodSTIData
    | MethodSVTData
    | MethodTOTData
    | MethodTRData
    | MethodWSTData
    | None
):
    """Create Data Row

     Create a new data row for a method

    Args:
        project_id (UUID):
        location_id (UUID):
        method_id (UUID):
        body (MethodCPTDataCreate | MethodDPDataCreate | MethodDTDataCreate | MethodPZDataCreate |
            MethodRCDDataCreate | MethodRPDataCreate | MethodSLBDataCreate | MethodSRSDataCreate |
            MethodSSDataCreate | MethodSTIDataCreate | MethodSVTDataCreate | MethodTOTDataCreate |
            MethodTRDataCreate | MethodWSTDataCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | MethodCPTData | MethodDPData | MethodDTData | MethodPZData | MethodRCDData | MethodRPData | MethodSLBData | MethodSRSData | MethodSSData | MethodSTIData | MethodSVTData | MethodTOTData | MethodTRData | MethodWSTData
    """

    return sync_detailed(
        project_id=project_id,
        location_id=location_id,
        method_id=method_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    project_id: UUID,
    location_id: UUID,
    method_id: UUID,
    *,
    client: AuthenticatedClient,
    body: MethodCPTDataCreate
    | MethodDPDataCreate
    | MethodDTDataCreate
    | MethodPZDataCreate
    | MethodRCDDataCreate
    | MethodRPDataCreate
    | MethodSLBDataCreate
    | MethodSRSDataCreate
    | MethodSSDataCreate
    | MethodSTIDataCreate
    | MethodSVTDataCreate
    | MethodTOTDataCreate
    | MethodTRDataCreate
    | MethodWSTDataCreate,
) -> Response[
    HTTPValidationError
    | MethodCPTData
    | MethodDPData
    | MethodDTData
    | MethodPZData
    | MethodRCDData
    | MethodRPData
    | MethodSLBData
    | MethodSRSData
    | MethodSSData
    | MethodSTIData
    | MethodSVTData
    | MethodTOTData
    | MethodTRData
    | MethodWSTData
]:
    """Create Data Row

     Create a new data row for a method

    Args:
        project_id (UUID):
        location_id (UUID):
        method_id (UUID):
        body (MethodCPTDataCreate | MethodDPDataCreate | MethodDTDataCreate | MethodPZDataCreate |
            MethodRCDDataCreate | MethodRPDataCreate | MethodSLBDataCreate | MethodSRSDataCreate |
            MethodSSDataCreate | MethodSTIDataCreate | MethodSVTDataCreate | MethodTOTDataCreate |
            MethodTRDataCreate | MethodWSTDataCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | MethodCPTData | MethodDPData | MethodDTData | MethodPZData | MethodRCDData | MethodRPData | MethodSLBData | MethodSRSData | MethodSSData | MethodSTIData | MethodSVTData | MethodTOTData | MethodTRData | MethodWSTData]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        location_id=location_id,
        method_id=method_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    project_id: UUID,
    location_id: UUID,
    method_id: UUID,
    *,
    client: AuthenticatedClient,
    body: MethodCPTDataCreate
    | MethodDPDataCreate
    | MethodDTDataCreate
    | MethodPZDataCreate
    | MethodRCDDataCreate
    | MethodRPDataCreate
    | MethodSLBDataCreate
    | MethodSRSDataCreate
    | MethodSSDataCreate
    | MethodSTIDataCreate
    | MethodSVTDataCreate
    | MethodTOTDataCreate
    | MethodTRDataCreate
    | MethodWSTDataCreate,
) -> (
    HTTPValidationError
    | MethodCPTData
    | MethodDPData
    | MethodDTData
    | MethodPZData
    | MethodRCDData
    | MethodRPData
    | MethodSLBData
    | MethodSRSData
    | MethodSSData
    | MethodSTIData
    | MethodSVTData
    | MethodTOTData
    | MethodTRData
    | MethodWSTData
    | None
):
    """Create Data Row

     Create a new data row for a method

    Args:
        project_id (UUID):
        location_id (UUID):
        method_id (UUID):
        body (MethodCPTDataCreate | MethodDPDataCreate | MethodDTDataCreate | MethodPZDataCreate |
            MethodRCDDataCreate | MethodRPDataCreate | MethodSLBDataCreate | MethodSRSDataCreate |
            MethodSSDataCreate | MethodSTIDataCreate | MethodSVTDataCreate | MethodTOTDataCreate |
            MethodTRDataCreate | MethodWSTDataCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | MethodCPTData | MethodDPData | MethodDTData | MethodPZData | MethodRCDData | MethodRPData | MethodSLBData | MethodSRSData | MethodSSData | MethodSTIData | MethodSVTData | MethodTOTData | MethodTRData | MethodWSTData
    """

    return (
        await asyncio_detailed(
            project_id=project_id,
            location_id=location_id,
            method_id=method_id,
            client=client,
            body=body,
        )
    ).parsed

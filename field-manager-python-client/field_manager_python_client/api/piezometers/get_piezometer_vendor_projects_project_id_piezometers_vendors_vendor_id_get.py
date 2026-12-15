from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.piezometer_vendor import PiezometerVendor
from ...types import Response


def _get_kwargs(
    project_id: UUID,
    vendor_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/projects/{project_id}/piezometers/vendors/{vendor_id}".format(
            project_id=quote(str(project_id), safe=""),
            vendor_id=quote(str(vendor_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HTTPValidationError | PiezometerVendor | None:
    if response.status_code == 200:
        response_200 = PiezometerVendor.from_dict(response.json())

        return response_200

    if response.status_code == 422:
        response_422 = HTTPValidationError.from_dict(response.json())

        return response_422

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[HTTPValidationError | PiezometerVendor]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    project_id: UUID,
    vendor_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[HTTPValidationError | PiezometerVendor]:
    """Get Piezometer Vendor

    Args:
        project_id (UUID):
        vendor_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | PiezometerVendor]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        vendor_id=vendor_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    project_id: UUID,
    vendor_id: UUID,
    *,
    client: AuthenticatedClient,
) -> HTTPValidationError | PiezometerVendor | None:
    """Get Piezometer Vendor

    Args:
        project_id (UUID):
        vendor_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | PiezometerVendor
    """

    return sync_detailed(
        project_id=project_id,
        vendor_id=vendor_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    project_id: UUID,
    vendor_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[HTTPValidationError | PiezometerVendor]:
    """Get Piezometer Vendor

    Args:
        project_id (UUID):
        vendor_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | PiezometerVendor]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        vendor_id=vendor_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    project_id: UUID,
    vendor_id: UUID,
    *,
    client: AuthenticatedClient,
) -> HTTPValidationError | PiezometerVendor | None:
    """Get Piezometer Vendor

    Args:
        project_id (UUID):
        vendor_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | PiezometerVendor
    """

    return (
        await asyncio_detailed(
            project_id=project_id,
            vendor_id=vendor_id,
            client=client,
        )
    ).parsed

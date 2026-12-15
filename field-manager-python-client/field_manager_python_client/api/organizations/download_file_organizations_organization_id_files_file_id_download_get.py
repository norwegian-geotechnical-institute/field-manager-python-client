from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.image_size import ImageSize
from ...types import UNSET, Response, Unset


def _get_kwargs(
    organization_id: UUID,
    file_id: UUID,
    *,
    size: ImageSize | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_size: str | Unset = UNSET
    if not isinstance(size, Unset):
        json_size = size.value

    params["size"] = json_size

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/organizations/{organization_id}/files/{file_id}/download".format(
            organization_id=quote(str(organization_id), safe=""),
            file_id=quote(str(file_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | HTTPValidationError | None:
    if response.status_code == 200:
        response_200 = response.json()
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
) -> Response[Any | HTTPValidationError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    organization_id: UUID,
    file_id: UUID,
    *,
    client: AuthenticatedClient,
    size: ImageSize | Unset = UNSET,
) -> Response[Any | HTTPValidationError]:
    """Download File

     Download the file blob content by organization_id and file_id

    Args:
        organization_id (UUID):
        file_id (UUID):
        size (ImageSize | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        file_id=file_id,
        size=size,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    organization_id: UUID,
    file_id: UUID,
    *,
    client: AuthenticatedClient,
    size: ImageSize | Unset = UNSET,
) -> Any | HTTPValidationError | None:
    """Download File

     Download the file blob content by organization_id and file_id

    Args:
        organization_id (UUID):
        file_id (UUID):
        size (ImageSize | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | HTTPValidationError
    """

    return sync_detailed(
        organization_id=organization_id,
        file_id=file_id,
        client=client,
        size=size,
    ).parsed


async def asyncio_detailed(
    organization_id: UUID,
    file_id: UUID,
    *,
    client: AuthenticatedClient,
    size: ImageSize | Unset = UNSET,
) -> Response[Any | HTTPValidationError]:
    """Download File

     Download the file blob content by organization_id and file_id

    Args:
        organization_id (UUID):
        file_id (UUID):
        size (ImageSize | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        file_id=file_id,
        size=size,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    organization_id: UUID,
    file_id: UUID,
    *,
    client: AuthenticatedClient,
    size: ImageSize | Unset = UNSET,
) -> Any | HTTPValidationError | None:
    """Download File

     Download the file blob content by organization_id and file_id

    Args:
        organization_id (UUID):
        file_id (UUID):
        size (ImageSize | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | HTTPValidationError
    """

    return (
        await asyncio_detailed(
            organization_id=organization_id,
            file_id=file_id,
            client=client,
            size=size,
        )
    ).parsed

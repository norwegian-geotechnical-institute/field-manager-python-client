from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.file import File
from ...models.file_type import FileType
from ...models.http_validation_error import HTTPValidationError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    project_id: UUID,
    location_id: UUID,
    method_id: UUID,
    *,
    file_type: FileType | None | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_file_type: None | str | Unset
    if isinstance(file_type, Unset):
        json_file_type = UNSET
    elif isinstance(file_type, FileType):
        json_file_type = file_type.value
    else:
        json_file_type = file_type
    params["file_type"] = json_file_type

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/projects/{project_id}/locations/{location_id}/methods/{method_id}/files".format(
            project_id=quote(str(project_id), safe=""),
            location_id=quote(str(location_id), safe=""),
            method_id=quote(str(method_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HTTPValidationError | list[File] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = File.from_dict(response_200_item_data)

            response_200.append(response_200_item)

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
) -> Response[HTTPValidationError | list[File]]:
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
    file_type: FileType | None | Unset = UNSET,
) -> Response[HTTPValidationError | list[File]]:
    """Get Files For Method

     Get the method's database file objects.

    Args:
        project_id (UUID):
        location_id (UUID):
        method_id (UUID):
        file_type (FileType | None | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | list[File]]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        location_id=location_id,
        method_id=method_id,
        file_type=file_type,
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
    file_type: FileType | None | Unset = UNSET,
) -> HTTPValidationError | list[File] | None:
    """Get Files For Method

     Get the method's database file objects.

    Args:
        project_id (UUID):
        location_id (UUID):
        method_id (UUID):
        file_type (FileType | None | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | list[File]
    """

    return sync_detailed(
        project_id=project_id,
        location_id=location_id,
        method_id=method_id,
        client=client,
        file_type=file_type,
    ).parsed


async def asyncio_detailed(
    project_id: UUID,
    location_id: UUID,
    method_id: UUID,
    *,
    client: AuthenticatedClient,
    file_type: FileType | None | Unset = UNSET,
) -> Response[HTTPValidationError | list[File]]:
    """Get Files For Method

     Get the method's database file objects.

    Args:
        project_id (UUID):
        location_id (UUID):
        method_id (UUID):
        file_type (FileType | None | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | list[File]]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        location_id=location_id,
        method_id=method_id,
        file_type=file_type,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    project_id: UUID,
    location_id: UUID,
    method_id: UUID,
    *,
    client: AuthenticatedClient,
    file_type: FileType | None | Unset = UNSET,
) -> HTTPValidationError | list[File] | None:
    """Get Files For Method

     Get the method's database file objects.

    Args:
        project_id (UUID):
        location_id (UUID):
        method_id (UUID):
        file_type (FileType | None | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | list[File]
    """

    return (
        await asyncio_detailed(
            project_id=project_id,
            location_id=location_id,
            method_id=method_id,
            client=client,
            file_type=file_type,
        )
    ).parsed

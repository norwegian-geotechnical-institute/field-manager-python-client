from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.file import File
from ...models.http_validation_error import HTTPValidationError
from ...types import Response


def _get_kwargs(
    project_id: UUID,
    shape_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/projects/{project_id}/shapes/{shape_id}/files".format(
            project_id=quote(str(project_id), safe=""),
            shape_id=quote(str(shape_id), safe=""),
        ),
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
    shape_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[HTTPValidationError | list[File]]:
    """Get Files

     Get all files attached to a shape

    Args:
        project_id (UUID):
        shape_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | list[File]]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        shape_id=shape_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    project_id: UUID,
    shape_id: UUID,
    *,
    client: AuthenticatedClient,
) -> HTTPValidationError | list[File] | None:
    """Get Files

     Get all files attached to a shape

    Args:
        project_id (UUID):
        shape_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | list[File]
    """

    return sync_detailed(
        project_id=project_id,
        shape_id=shape_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    project_id: UUID,
    shape_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[HTTPValidationError | list[File]]:
    """Get Files

     Get all files attached to a shape

    Args:
        project_id (UUID):
        shape_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | list[File]]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        shape_id=shape_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    project_id: UUID,
    shape_id: UUID,
    *,
    client: AuthenticatedClient,
) -> HTTPValidationError | list[File] | None:
    """Get Files

     Get all files attached to a shape

    Args:
        project_id (UUID):
        shape_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | list[File]
    """

    return (
        await asyncio_detailed(
            project_id=project_id,
            shape_id=shape_id,
            client=client,
        )
    ).parsed

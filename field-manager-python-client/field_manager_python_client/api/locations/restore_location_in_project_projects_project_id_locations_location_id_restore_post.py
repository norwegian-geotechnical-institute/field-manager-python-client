from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.location import Location
from ...types import Response


def _get_kwargs(
    project_id: UUID,
    location_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/projects/{project_id}/locations/{location_id}/restore".format(
            project_id=quote(str(project_id), safe=""),
            location_id=quote(str(location_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HTTPValidationError | Location | None:
    if response.status_code == 200:
        response_200 = Location.from_dict(response.json())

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
) -> Response[HTTPValidationError | Location]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    project_id: UUID,
    location_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[HTTPValidationError | Location]:
    """Restore Location In Project

     Restore a soft deleted location.

    Locations with active samples can't be restored yet (501), and a location can't be restored if an
    active location
    in the project already has the same name (409).
    Locations that aren't deleted are returned unchanged.

    Args:
        project_id (UUID):
        location_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | Location]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        location_id=location_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    project_id: UUID,
    location_id: UUID,
    *,
    client: AuthenticatedClient,
) -> HTTPValidationError | Location | None:
    """Restore Location In Project

     Restore a soft deleted location.

    Locations with active samples can't be restored yet (501), and a location can't be restored if an
    active location
    in the project already has the same name (409).
    Locations that aren't deleted are returned unchanged.

    Args:
        project_id (UUID):
        location_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | Location
    """

    return sync_detailed(
        project_id=project_id,
        location_id=location_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    project_id: UUID,
    location_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[HTTPValidationError | Location]:
    """Restore Location In Project

     Restore a soft deleted location.

    Locations with active samples can't be restored yet (501), and a location can't be restored if an
    active location
    in the project already has the same name (409).
    Locations that aren't deleted are returned unchanged.

    Args:
        project_id (UUID):
        location_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | Location]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        location_id=location_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    project_id: UUID,
    location_id: UUID,
    *,
    client: AuthenticatedClient,
) -> HTTPValidationError | Location | None:
    """Restore Location In Project

     Restore a soft deleted location.

    Locations with active samples can't be restored yet (501), and a location can't be restored if an
    active location
    in the project already has the same name (409).
    Locations that aren't deleted are returned unchanged.

    Args:
        project_id (UUID):
        location_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | Location
    """

    return (
        await asyncio_detailed(
            project_id=project_id,
            location_id=location_id,
            client=client,
        )
    ).parsed

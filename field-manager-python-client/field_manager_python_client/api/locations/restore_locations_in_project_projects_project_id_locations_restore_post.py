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
    *,
    body: list[UUID],
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/projects/{project_id}/locations/restore".format(
            project_id=quote(str(project_id), safe=""),
        ),
    }

    _kwargs["json"] = []
    for body_item_data in body:
        body_item = str(body_item_data)
        _kwargs["json"].append(body_item)

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HTTPValidationError | list[Location] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = Location.from_dict(response_200_item_data)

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
) -> Response[HTTPValidationError | list[Location]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    project_id: UUID,
    *,
    client: AuthenticatedClient,
    body: list[UUID],
) -> Response[HTTPValidationError | list[Location]]:
    """Restore Locations In Project

     Restore multiple soft deleted locations in a project.

    All or nothing: if any location can't be restored, none are.
    Locations with active samples can't be restored yet (501), and a location can't be restored if an
    active location
    in the project already has the same name (409).
    Locations that aren't deleted are returned unchanged.

    Args:
        project_id (UUID):
        body (list[UUID]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | list[Location]]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    project_id: UUID,
    *,
    client: AuthenticatedClient,
    body: list[UUID],
) -> HTTPValidationError | list[Location] | None:
    """Restore Locations In Project

     Restore multiple soft deleted locations in a project.

    All or nothing: if any location can't be restored, none are.
    Locations with active samples can't be restored yet (501), and a location can't be restored if an
    active location
    in the project already has the same name (409).
    Locations that aren't deleted are returned unchanged.

    Args:
        project_id (UUID):
        body (list[UUID]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | list[Location]
    """

    return sync_detailed(
        project_id=project_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    project_id: UUID,
    *,
    client: AuthenticatedClient,
    body: list[UUID],
) -> Response[HTTPValidationError | list[Location]]:
    """Restore Locations In Project

     Restore multiple soft deleted locations in a project.

    All or nothing: if any location can't be restored, none are.
    Locations with active samples can't be restored yet (501), and a location can't be restored if an
    active location
    in the project already has the same name (409).
    Locations that aren't deleted are returned unchanged.

    Args:
        project_id (UUID):
        body (list[UUID]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | list[Location]]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    project_id: UUID,
    *,
    client: AuthenticatedClient,
    body: list[UUID],
) -> HTTPValidationError | list[Location] | None:
    """Restore Locations In Project

     Restore multiple soft deleted locations in a project.

    All or nothing: if any location can't be restored, none are.
    Locations with active samples can't be restored yet (501), and a location can't be restored if an
    active location
    in the project already has the same name (409).
    Locations that aren't deleted are returned unchanged.

    Args:
        project_id (UUID):
        body (list[UUID]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | list[Location]
    """

    return (
        await asyncio_detailed(
            project_id=project_id,
            client=client,
            body=body,
        )
    ).parsed

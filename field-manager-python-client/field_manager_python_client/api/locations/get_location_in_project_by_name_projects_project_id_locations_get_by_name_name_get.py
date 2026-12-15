from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.location_summary import LocationSummary
from ...types import Response


def _get_kwargs(
    project_id: UUID,
    name: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/projects/{project_id}/locations/get_by_name/{name}".format(
            project_id=quote(str(project_id), safe=""),
            name=quote(str(name), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HTTPValidationError | LocationSummary | None:
    if response.status_code == 200:
        response_200 = LocationSummary.from_dict(response.json())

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
) -> Response[HTTPValidationError | LocationSummary]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    project_id: UUID,
    name: str,
    *,
    client: AuthenticatedClient,
) -> Response[HTTPValidationError | LocationSummary]:
    """Get Location In Project By Name

     Return a specific location

    Args:
        project_id (UUID):
        name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | LocationSummary]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        name=name,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    project_id: UUID,
    name: str,
    *,
    client: AuthenticatedClient,
) -> HTTPValidationError | LocationSummary | None:
    """Get Location In Project By Name

     Return a specific location

    Args:
        project_id (UUID):
        name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | LocationSummary
    """

    return sync_detailed(
        project_id=project_id,
        name=name,
        client=client,
    ).parsed


async def asyncio_detailed(
    project_id: UUID,
    name: str,
    *,
    client: AuthenticatedClient,
) -> Response[HTTPValidationError | LocationSummary]:
    """Get Location In Project By Name

     Return a specific location

    Args:
        project_id (UUID):
        name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | LocationSummary]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        name=name,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    project_id: UUID,
    name: str,
    *,
    client: AuthenticatedClient,
) -> HTTPValidationError | LocationSummary | None:
    """Get Location In Project By Name

     Return a specific location

    Args:
        project_id (UUID):
        name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | LocationSummary
    """

    return (
        await asyncio_detailed(
            project_id=project_id,
            name=name,
            client=client,
        )
    ).parsed

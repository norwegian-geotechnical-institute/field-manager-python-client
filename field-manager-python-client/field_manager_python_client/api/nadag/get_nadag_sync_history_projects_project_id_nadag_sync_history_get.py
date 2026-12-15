from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.sync_history import SyncHistory
from ...types import UNSET, Response, Unset


def _get_kwargs(
    project_id: UUID,
    *,
    limit: int | Unset = 100,
    skip: int | Unset = 0,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["limit"] = limit

    params["skip"] = skip

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/projects/{project_id}/nadag_sync/history".format(
            project_id=quote(str(project_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HTTPValidationError | SyncHistory | None:
    if response.status_code == 200:
        response_200 = SyncHistory.from_dict(response.json())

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
) -> Response[HTTPValidationError | SyncHistory]:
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
    limit: int | Unset = 100,
    skip: int | Unset = 0,
) -> Response[HTTPValidationError | SyncHistory]:
    """Get Nadag Sync History

     Get detailed NADAG sync history, blockers, and a capped list of the latest failed sync rows for a
    project.

    This endpoint is not maintained, but may be revived/changed in the future.

    Args:
        project_id (UUID):
        limit (int | Unset):  Default: 100.
        skip (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | SyncHistory]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        limit=limit,
        skip=skip,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    project_id: UUID,
    *,
    client: AuthenticatedClient,
    limit: int | Unset = 100,
    skip: int | Unset = 0,
) -> HTTPValidationError | SyncHistory | None:
    """Get Nadag Sync History

     Get detailed NADAG sync history, blockers, and a capped list of the latest failed sync rows for a
    project.

    This endpoint is not maintained, but may be revived/changed in the future.

    Args:
        project_id (UUID):
        limit (int | Unset):  Default: 100.
        skip (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | SyncHistory
    """

    return sync_detailed(
        project_id=project_id,
        client=client,
        limit=limit,
        skip=skip,
    ).parsed


async def asyncio_detailed(
    project_id: UUID,
    *,
    client: AuthenticatedClient,
    limit: int | Unset = 100,
    skip: int | Unset = 0,
) -> Response[HTTPValidationError | SyncHistory]:
    """Get Nadag Sync History

     Get detailed NADAG sync history, blockers, and a capped list of the latest failed sync rows for a
    project.

    This endpoint is not maintained, but may be revived/changed in the future.

    Args:
        project_id (UUID):
        limit (int | Unset):  Default: 100.
        skip (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | SyncHistory]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        limit=limit,
        skip=skip,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    project_id: UUID,
    *,
    client: AuthenticatedClient,
    limit: int | Unset = 100,
    skip: int | Unset = 0,
) -> HTTPValidationError | SyncHistory | None:
    """Get Nadag Sync History

     Get detailed NADAG sync history, blockers, and a capped list of the latest failed sync rows for a
    project.

    This endpoint is not maintained, but may be revived/changed in the future.

    Args:
        project_id (UUID):
        limit (int | Unset):  Default: 100.
        skip (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | SyncHistory
    """

    return (
        await asyncio_detailed(
            project_id=project_id,
            client=client,
            limit=limit,
            skip=skip,
        )
    ).parsed

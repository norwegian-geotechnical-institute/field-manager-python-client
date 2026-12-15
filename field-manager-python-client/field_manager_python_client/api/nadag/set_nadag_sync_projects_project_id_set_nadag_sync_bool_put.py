from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...types import UNSET, Response


def _get_kwargs(
    project_id: UUID,
    *,
    sync_with_nadag: bool,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["sync_with_nadag"] = sync_with_nadag

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/projects/{project_id}/set_nadag_sync_bool".format(
            project_id=quote(str(project_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HTTPValidationError | bool | None:
    if response.status_code == 200:
        response_200 = cast(bool, response.json())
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
) -> Response[HTTPValidationError | bool]:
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
    sync_with_nadag: bool,
) -> Response[HTTPValidationError | bool]:
    """Set Nadag Sync

     Set the project.sync_with_nadag flag explicitly, without evaluating the project's methods.
    Requires organization admin or application admin. This does not submit data to NADAG.

    Like the recalculation, this only applies to NGF projects in organizations with NADAG sync enabled;
    other projects
    are returned unchanged. The project's updated_at (and thereby last_updated) is not changed.

    Returns the project's sync_with_nadag flag after the call (the requested value, or the unchanged
    flag if the
    project was not eligible for change).

    Args:
        project_id (UUID):
        sync_with_nadag (bool): The value to set project.sync_with_nadag to.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | bool]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        sync_with_nadag=sync_with_nadag,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    project_id: UUID,
    *,
    client: AuthenticatedClient,
    sync_with_nadag: bool,
) -> HTTPValidationError | bool | None:
    """Set Nadag Sync

     Set the project.sync_with_nadag flag explicitly, without evaluating the project's methods.
    Requires organization admin or application admin. This does not submit data to NADAG.

    Like the recalculation, this only applies to NGF projects in organizations with NADAG sync enabled;
    other projects
    are returned unchanged. The project's updated_at (and thereby last_updated) is not changed.

    Returns the project's sync_with_nadag flag after the call (the requested value, or the unchanged
    flag if the
    project was not eligible for change).

    Args:
        project_id (UUID):
        sync_with_nadag (bool): The value to set project.sync_with_nadag to.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | bool
    """

    return sync_detailed(
        project_id=project_id,
        client=client,
        sync_with_nadag=sync_with_nadag,
    ).parsed


async def asyncio_detailed(
    project_id: UUID,
    *,
    client: AuthenticatedClient,
    sync_with_nadag: bool,
) -> Response[HTTPValidationError | bool]:
    """Set Nadag Sync

     Set the project.sync_with_nadag flag explicitly, without evaluating the project's methods.
    Requires organization admin or application admin. This does not submit data to NADAG.

    Like the recalculation, this only applies to NGF projects in organizations with NADAG sync enabled;
    other projects
    are returned unchanged. The project's updated_at (and thereby last_updated) is not changed.

    Returns the project's sync_with_nadag flag after the call (the requested value, or the unchanged
    flag if the
    project was not eligible for change).

    Args:
        project_id (UUID):
        sync_with_nadag (bool): The value to set project.sync_with_nadag to.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | bool]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        sync_with_nadag=sync_with_nadag,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    project_id: UUID,
    *,
    client: AuthenticatedClient,
    sync_with_nadag: bool,
) -> HTTPValidationError | bool | None:
    """Set Nadag Sync

     Set the project.sync_with_nadag flag explicitly, without evaluating the project's methods.
    Requires organization admin or application admin. This does not submit data to NADAG.

    Like the recalculation, this only applies to NGF projects in organizations with NADAG sync enabled;
    other projects
    are returned unchanged. The project's updated_at (and thereby last_updated) is not changed.

    Returns the project's sync_with_nadag flag after the call (the requested value, or the unchanged
    flag if the
    project was not eligible for change).

    Args:
        project_id (UUID):
        sync_with_nadag (bool): The value to set project.sync_with_nadag to.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | bool
    """

    return (
        await asyncio_detailed(
            project_id=project_id,
            client=client,
            sync_with_nadag=sync_with_nadag,
        )
    ).parsed

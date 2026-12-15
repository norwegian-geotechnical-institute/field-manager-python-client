from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.project_info import ProjectInfo
from ...models.project_update import ProjectUpdate
from ...types import Response


def _get_kwargs(
    project_id: UUID,
    *,
    body: ProjectUpdate,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/projects/{project_id}".format(
            project_id=quote(str(project_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HTTPValidationError | ProjectInfo | None:
    if response.status_code == 200:
        response_200 = ProjectInfo.from_dict(response.json())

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
) -> Response[HTTPValidationError | ProjectInfo]:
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
    body: ProjectUpdate,
) -> Response[HTTPValidationError | ProjectInfo]:
    """Update Project

     Update a project with passed project_in.

    If srid is changed, then all location and cross section values are transformed from the old srid to
    the new srid.
    The location should not move on the map.

    Args:
        project_id (UUID):
        body (ProjectUpdate):  Example: {'external_id': '2020193232', 'height_reference':
            'NN2000', 'name': 'Project Name', 'srid': 3857}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | ProjectInfo]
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
    body: ProjectUpdate,
) -> HTTPValidationError | ProjectInfo | None:
    """Update Project

     Update a project with passed project_in.

    If srid is changed, then all location and cross section values are transformed from the old srid to
    the new srid.
    The location should not move on the map.

    Args:
        project_id (UUID):
        body (ProjectUpdate):  Example: {'external_id': '2020193232', 'height_reference':
            'NN2000', 'name': 'Project Name', 'srid': 3857}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | ProjectInfo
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
    body: ProjectUpdate,
) -> Response[HTTPValidationError | ProjectInfo]:
    """Update Project

     Update a project with passed project_in.

    If srid is changed, then all location and cross section values are transformed from the old srid to
    the new srid.
    The location should not move on the map.

    Args:
        project_id (UUID):
        body (ProjectUpdate):  Example: {'external_id': '2020193232', 'height_reference':
            'NN2000', 'name': 'Project Name', 'srid': 3857}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | ProjectInfo]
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
    body: ProjectUpdate,
) -> HTTPValidationError | ProjectInfo | None:
    """Update Project

     Update a project with passed project_in.

    If srid is changed, then all location and cross section values are transformed from the old srid to
    the new srid.
    The location should not move on the map.

    Args:
        project_id (UUID):
        body (ProjectUpdate):  Example: {'external_id': '2020193232', 'height_reference':
            'NN2000', 'name': 'Project Name', 'srid': 3857}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | ProjectInfo
    """

    return (
        await asyncio_detailed(
            project_id=project_id,
            client=client,
            body=body,
        )
    ).parsed

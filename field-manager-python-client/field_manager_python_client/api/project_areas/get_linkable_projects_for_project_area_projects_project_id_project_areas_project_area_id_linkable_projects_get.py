from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.project_area_linkable_project import ProjectAreaLinkableProject
from ...types import Response


def _get_kwargs(
    project_id: UUID,
    project_area_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/projects/{project_id}/project_areas/{project_area_id}/linkable_projects".format(
            project_id=quote(str(project_id), safe=""),
            project_area_id=quote(str(project_area_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HTTPValidationError | list[ProjectAreaLinkableProject] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = ProjectAreaLinkableProject.from_dict(response_200_item_data)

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
) -> Response[HTTPValidationError | list[ProjectAreaLinkableProject]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    project_id: UUID,
    project_area_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[HTTPValidationError | list[ProjectAreaLinkableProject]]:
    """Get Linkable Projects For Project Area

     Get projects with locations inside a project area that can be linked to the current project.

    Args:
        project_id (UUID):
        project_area_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | list[ProjectAreaLinkableProject]]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        project_area_id=project_area_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    project_id: UUID,
    project_area_id: UUID,
    *,
    client: AuthenticatedClient,
) -> HTTPValidationError | list[ProjectAreaLinkableProject] | None:
    """Get Linkable Projects For Project Area

     Get projects with locations inside a project area that can be linked to the current project.

    Args:
        project_id (UUID):
        project_area_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | list[ProjectAreaLinkableProject]
    """

    return sync_detailed(
        project_id=project_id,
        project_area_id=project_area_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    project_id: UUID,
    project_area_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[HTTPValidationError | list[ProjectAreaLinkableProject]]:
    """Get Linkable Projects For Project Area

     Get projects with locations inside a project area that can be linked to the current project.

    Args:
        project_id (UUID):
        project_area_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | list[ProjectAreaLinkableProject]]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        project_area_id=project_area_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    project_id: UUID,
    project_area_id: UUID,
    *,
    client: AuthenticatedClient,
) -> HTTPValidationError | list[ProjectAreaLinkableProject] | None:
    """Get Linkable Projects For Project Area

     Get projects with locations inside a project area that can be linked to the current project.

    Args:
        project_id (UUID):
        project_area_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | list[ProjectAreaLinkableProject]
    """

    return (
        await asyncio_detailed(
            project_id=project_id,
            project_area_id=project_area_id,
            client=client,
        )
    ).parsed

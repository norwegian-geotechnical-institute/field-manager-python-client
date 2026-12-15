from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.project import Project
from ...types import Response


def _get_kwargs(
    project_id: UUID,
    linked_project_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/projects/{project_id}/linked_projects/{linked_project_id}".format(
            project_id=quote(str(project_id), safe=""),
            linked_project_id=quote(str(linked_project_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HTTPValidationError | Project | None:
    if response.status_code == 200:
        response_200 = Project.from_dict(response.json())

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
) -> Response[HTTPValidationError | Project]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    project_id: UUID,
    linked_project_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[HTTPValidationError | Project]:
    """Unlink Linked Project

     Unlink linked project to a project by project_id.

    Args:
        project_id (UUID):
        linked_project_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | Project]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        linked_project_id=linked_project_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    project_id: UUID,
    linked_project_id: UUID,
    *,
    client: AuthenticatedClient,
) -> HTTPValidationError | Project | None:
    """Unlink Linked Project

     Unlink linked project to a project by project_id.

    Args:
        project_id (UUID):
        linked_project_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | Project
    """

    return sync_detailed(
        project_id=project_id,
        linked_project_id=linked_project_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    project_id: UUID,
    linked_project_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[HTTPValidationError | Project]:
    """Unlink Linked Project

     Unlink linked project to a project by project_id.

    Args:
        project_id (UUID):
        linked_project_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | Project]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        linked_project_id=linked_project_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    project_id: UUID,
    linked_project_id: UUID,
    *,
    client: AuthenticatedClient,
) -> HTTPValidationError | Project | None:
    """Unlink Linked Project

     Unlink linked project to a project by project_id.

    Args:
        project_id (UUID):
        linked_project_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | Project
    """

    return (
        await asyncio_detailed(
            project_id=project_id,
            linked_project_id=linked_project_id,
            client=client,
        )
    ).parsed

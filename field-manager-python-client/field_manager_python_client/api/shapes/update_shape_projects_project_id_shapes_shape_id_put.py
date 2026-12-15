from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.shape import Shape
from ...models.shape_update import ShapeUpdate
from ...types import Response


def _get_kwargs(
    project_id: UUID,
    shape_id: UUID,
    *,
    body: ShapeUpdate,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/projects/{project_id}/shapes/{shape_id}".format(
            project_id=quote(str(project_id), safe=""),
            shape_id=quote(str(shape_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HTTPValidationError | Shape | None:
    if response.status_code == 200:
        response_200 = Shape.from_dict(response.json())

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
) -> Response[HTTPValidationError | Shape]:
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
    body: ShapeUpdate,
) -> Response[HTTPValidationError | Shape]:
    """Update Shape

     Update a Shape

    Args:
        project_id (UUID):
        shape_id (UUID):
        body (ShapeUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | Shape]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        shape_id=shape_id,
        body=body,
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
    body: ShapeUpdate,
) -> HTTPValidationError | Shape | None:
    """Update Shape

     Update a Shape

    Args:
        project_id (UUID):
        shape_id (UUID):
        body (ShapeUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | Shape
    """

    return sync_detailed(
        project_id=project_id,
        shape_id=shape_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    project_id: UUID,
    shape_id: UUID,
    *,
    client: AuthenticatedClient,
    body: ShapeUpdate,
) -> Response[HTTPValidationError | Shape]:
    """Update Shape

     Update a Shape

    Args:
        project_id (UUID):
        shape_id (UUID):
        body (ShapeUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | Shape]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        shape_id=shape_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    project_id: UUID,
    shape_id: UUID,
    *,
    client: AuthenticatedClient,
    body: ShapeUpdate,
) -> HTTPValidationError | Shape | None:
    """Update Shape

     Update a Shape

    Args:
        project_id (UUID):
        shape_id (UUID):
        body (ShapeUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | Shape
    """

    return (
        await asyncio_detailed(
            project_id=project_id,
            shape_id=shape_id,
            client=client,
            body=body,
        )
    ).parsed

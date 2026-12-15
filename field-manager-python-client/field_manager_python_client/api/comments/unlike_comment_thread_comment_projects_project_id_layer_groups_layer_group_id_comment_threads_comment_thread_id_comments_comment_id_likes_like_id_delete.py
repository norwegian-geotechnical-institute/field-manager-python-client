from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.like import Like
from ...types import UNSET, Response


def _get_kwargs(
    project_id: UUID,
    layer_group_id: UUID,
    comment_thread_id: UUID,
    comment_id: UUID,
    like_id: UUID,
    *,
    location_id: UUID,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_location_id = str(location_id)
    params["location_id"] = json_location_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/projects/{project_id}/layer-groups/{layer_group_id}/comment-threads/{comment_thread_id}/comments/{comment_id}/likes/{like_id}".format(
            project_id=quote(str(project_id), safe=""),
            layer_group_id=quote(str(layer_group_id), safe=""),
            comment_thread_id=quote(str(comment_thread_id), safe=""),
            comment_id=quote(str(comment_id), safe=""),
            like_id=quote(str(like_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HTTPValidationError | Like | None:
    if response.status_code == 200:
        response_200 = Like.from_dict(response.json())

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
) -> Response[HTTPValidationError | Like]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    project_id: UUID,
    layer_group_id: UUID,
    comment_thread_id: UUID,
    comment_id: UUID,
    like_id: UUID,
    *,
    client: AuthenticatedClient,
    location_id: UUID,
) -> Response[HTTPValidationError | Like]:
    """Unlike Comment Thread Comment

     Remove your own like from a comment in a layer-interpretation thread.

    Args:
        project_id (UUID):
        layer_group_id (UUID):
        comment_thread_id (UUID):
        comment_id (UUID):
        like_id (UUID):
        location_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | Like]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        layer_group_id=layer_group_id,
        comment_thread_id=comment_thread_id,
        comment_id=comment_id,
        like_id=like_id,
        location_id=location_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    project_id: UUID,
    layer_group_id: UUID,
    comment_thread_id: UUID,
    comment_id: UUID,
    like_id: UUID,
    *,
    client: AuthenticatedClient,
    location_id: UUID,
) -> HTTPValidationError | Like | None:
    """Unlike Comment Thread Comment

     Remove your own like from a comment in a layer-interpretation thread.

    Args:
        project_id (UUID):
        layer_group_id (UUID):
        comment_thread_id (UUID):
        comment_id (UUID):
        like_id (UUID):
        location_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | Like
    """

    return sync_detailed(
        project_id=project_id,
        layer_group_id=layer_group_id,
        comment_thread_id=comment_thread_id,
        comment_id=comment_id,
        like_id=like_id,
        client=client,
        location_id=location_id,
    ).parsed


async def asyncio_detailed(
    project_id: UUID,
    layer_group_id: UUID,
    comment_thread_id: UUID,
    comment_id: UUID,
    like_id: UUID,
    *,
    client: AuthenticatedClient,
    location_id: UUID,
) -> Response[HTTPValidationError | Like]:
    """Unlike Comment Thread Comment

     Remove your own like from a comment in a layer-interpretation thread.

    Args:
        project_id (UUID):
        layer_group_id (UUID):
        comment_thread_id (UUID):
        comment_id (UUID):
        like_id (UUID):
        location_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | Like]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        layer_group_id=layer_group_id,
        comment_thread_id=comment_thread_id,
        comment_id=comment_id,
        like_id=like_id,
        location_id=location_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    project_id: UUID,
    layer_group_id: UUID,
    comment_thread_id: UUID,
    comment_id: UUID,
    like_id: UUID,
    *,
    client: AuthenticatedClient,
    location_id: UUID,
) -> HTTPValidationError | Like | None:
    """Unlike Comment Thread Comment

     Remove your own like from a comment in a layer-interpretation thread.

    Args:
        project_id (UUID):
        layer_group_id (UUID):
        comment_thread_id (UUID):
        comment_id (UUID):
        like_id (UUID):
        location_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | Like
    """

    return (
        await asyncio_detailed(
            project_id=project_id,
            layer_group_id=layer_group_id,
            comment_thread_id=comment_thread_id,
            comment_id=comment_id,
            like_id=like_id,
            client=client,
            location_id=location_id,
        )
    ).parsed

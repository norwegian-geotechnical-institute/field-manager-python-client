from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.comment_thread import CommentThread
from ...models.http_validation_error import HTTPValidationError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    project_id: UUID,
    layer_group_id: UUID,
    *,
    location_id: UUID,
    layer_group_location_association_id: None | Unset | UUID = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_location_id = str(location_id)
    params["location_id"] = json_location_id

    json_layer_group_location_association_id: None | str | Unset
    if isinstance(layer_group_location_association_id, Unset):
        json_layer_group_location_association_id = UNSET
    elif isinstance(layer_group_location_association_id, UUID):
        json_layer_group_location_association_id = str(layer_group_location_association_id)
    else:
        json_layer_group_location_association_id = layer_group_location_association_id
    params["layer_group_location_association_id"] = json_layer_group_location_association_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/projects/{project_id}/layer-groups/{layer_group_id}/comment-threads".format(
            project_id=quote(str(project_id), safe=""),
            layer_group_id=quote(str(layer_group_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HTTPValidationError | list[CommentThread] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = CommentThread.from_dict(response_200_item_data)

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
) -> Response[HTTPValidationError | list[CommentThread]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    project_id: UUID,
    layer_group_id: UUID,
    *,
    client: AuthenticatedClient,
    location_id: UUID,
    layer_group_location_association_id: None | Unset | UUID = UNSET,
) -> Response[HTTPValidationError | list[CommentThread]]:
    """Get Comment Threads

     Get comment threads on a location's interpretations in a layer group owned by ``project_id``.

    ``location_id`` may belong to a project linked from ``project_id``.

    Args:
        project_id (UUID):
        layer_group_id (UUID):
        location_id (UUID):
        layer_group_location_association_id (None | Unset | UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | list[CommentThread]]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        layer_group_id=layer_group_id,
        location_id=location_id,
        layer_group_location_association_id=layer_group_location_association_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    project_id: UUID,
    layer_group_id: UUID,
    *,
    client: AuthenticatedClient,
    location_id: UUID,
    layer_group_location_association_id: None | Unset | UUID = UNSET,
) -> HTTPValidationError | list[CommentThread] | None:
    """Get Comment Threads

     Get comment threads on a location's interpretations in a layer group owned by ``project_id``.

    ``location_id`` may belong to a project linked from ``project_id``.

    Args:
        project_id (UUID):
        layer_group_id (UUID):
        location_id (UUID):
        layer_group_location_association_id (None | Unset | UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | list[CommentThread]
    """

    return sync_detailed(
        project_id=project_id,
        layer_group_id=layer_group_id,
        client=client,
        location_id=location_id,
        layer_group_location_association_id=layer_group_location_association_id,
    ).parsed


async def asyncio_detailed(
    project_id: UUID,
    layer_group_id: UUID,
    *,
    client: AuthenticatedClient,
    location_id: UUID,
    layer_group_location_association_id: None | Unset | UUID = UNSET,
) -> Response[HTTPValidationError | list[CommentThread]]:
    """Get Comment Threads

     Get comment threads on a location's interpretations in a layer group owned by ``project_id``.

    ``location_id`` may belong to a project linked from ``project_id``.

    Args:
        project_id (UUID):
        layer_group_id (UUID):
        location_id (UUID):
        layer_group_location_association_id (None | Unset | UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | list[CommentThread]]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        layer_group_id=layer_group_id,
        location_id=location_id,
        layer_group_location_association_id=layer_group_location_association_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    project_id: UUID,
    layer_group_id: UUID,
    *,
    client: AuthenticatedClient,
    location_id: UUID,
    layer_group_location_association_id: None | Unset | UUID = UNSET,
) -> HTTPValidationError | list[CommentThread] | None:
    """Get Comment Threads

     Get comment threads on a location's interpretations in a layer group owned by ``project_id``.

    ``location_id`` may belong to a project linked from ``project_id``.

    Args:
        project_id (UUID):
        layer_group_id (UUID):
        location_id (UUID):
        layer_group_location_association_id (None | Unset | UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | list[CommentThread]
    """

    return (
        await asyncio_detailed(
            project_id=project_id,
            layer_group_id=layer_group_id,
            client=client,
            location_id=location_id,
            layer_group_location_association_id=layer_group_location_association_id,
        )
    ).parsed

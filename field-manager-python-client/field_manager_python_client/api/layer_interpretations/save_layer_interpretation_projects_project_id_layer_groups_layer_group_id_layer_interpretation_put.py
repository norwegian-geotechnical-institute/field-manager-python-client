from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.save_layer_interpretation_request import SaveLayerInterpretationRequest
from ...models.save_layer_interpretation_response import SaveLayerInterpretationResponse
from ...types import UNSET, Response


def _get_kwargs(
    project_id: UUID,
    layer_group_id: UUID,
    *,
    body: SaveLayerInterpretationRequest,
    location_id: UUID,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    json_location_id = str(location_id)
    params["location_id"] = json_location_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/projects/{project_id}/layer-groups/{layer_group_id}/layer-interpretation".format(
            project_id=quote(str(project_id), safe=""),
            layer_group_id=quote(str(layer_group_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HTTPValidationError | SaveLayerInterpretationResponse | None:
    if response.status_code == 200:
        response_200 = SaveLayerInterpretationResponse.from_dict(response.json())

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
) -> Response[HTTPValidationError | SaveLayerInterpretationResponse]:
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
    body: SaveLayerInterpretationRequest,
    location_id: UUID,
) -> Response[HTTPValidationError | SaveLayerInterpretationResponse]:
    """Save Layer Interpretation

     Save a layer interpretation for a location in a project layer group, replacing all existing
    intervals.

    ``location_id`` may belong to a project linked from ``project_id``.

    Args:
        project_id (UUID):
        layer_group_id (UUID):
        location_id (UUID):
        body (SaveLayerInterpretationRequest): Request schema for saving layer interpretation.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | SaveLayerInterpretationResponse]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        layer_group_id=layer_group_id,
        body=body,
        location_id=location_id,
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
    body: SaveLayerInterpretationRequest,
    location_id: UUID,
) -> HTTPValidationError | SaveLayerInterpretationResponse | None:
    """Save Layer Interpretation

     Save a layer interpretation for a location in a project layer group, replacing all existing
    intervals.

    ``location_id`` may belong to a project linked from ``project_id``.

    Args:
        project_id (UUID):
        layer_group_id (UUID):
        location_id (UUID):
        body (SaveLayerInterpretationRequest): Request schema for saving layer interpretation.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | SaveLayerInterpretationResponse
    """

    return sync_detailed(
        project_id=project_id,
        layer_group_id=layer_group_id,
        client=client,
        body=body,
        location_id=location_id,
    ).parsed


async def asyncio_detailed(
    project_id: UUID,
    layer_group_id: UUID,
    *,
    client: AuthenticatedClient,
    body: SaveLayerInterpretationRequest,
    location_id: UUID,
) -> Response[HTTPValidationError | SaveLayerInterpretationResponse]:
    """Save Layer Interpretation

     Save a layer interpretation for a location in a project layer group, replacing all existing
    intervals.

    ``location_id`` may belong to a project linked from ``project_id``.

    Args:
        project_id (UUID):
        layer_group_id (UUID):
        location_id (UUID):
        body (SaveLayerInterpretationRequest): Request schema for saving layer interpretation.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | SaveLayerInterpretationResponse]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        layer_group_id=layer_group_id,
        body=body,
        location_id=location_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    project_id: UUID,
    layer_group_id: UUID,
    *,
    client: AuthenticatedClient,
    body: SaveLayerInterpretationRequest,
    location_id: UUID,
) -> HTTPValidationError | SaveLayerInterpretationResponse | None:
    """Save Layer Interpretation

     Save a layer interpretation for a location in a project layer group, replacing all existing
    intervals.

    ``location_id`` may belong to a project linked from ``project_id``.

    Args:
        project_id (UUID):
        layer_group_id (UUID):
        location_id (UUID):
        body (SaveLayerInterpretationRequest): Request schema for saving layer interpretation.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | SaveLayerInterpretationResponse
    """

    return (
        await asyncio_detailed(
            project_id=project_id,
            layer_group_id=layer_group_id,
            client=client,
            body=body,
            location_id=location_id,
        )
    ).parsed

from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.create_cross_section_lines_projects_project_id_cross_sections_lines_format_post_format import (
    CreateCrossSectionLinesProjectsProjectIdCrossSectionsLinesFormatPostFormat,
)
from ...models.http_validation_error import HTTPValidationError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    project_id: UUID,
    format_: CreateCrossSectionLinesProjectsProjectIdCrossSectionsLinesFormatPostFormat,
    *,
    cross_section_ids: list[UUID] | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_cross_section_ids: list[str] | Unset = UNSET
    if not isinstance(cross_section_ids, Unset):
        json_cross_section_ids = []
        for cross_section_ids_item_data in cross_section_ids:
            cross_section_ids_item = str(cross_section_ids_item_data)
            json_cross_section_ids.append(cross_section_ids_item)

    params["cross_section_ids"] = json_cross_section_ids

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/projects/{project_id}/cross_sections/lines/{format_}".format(
            project_id=quote(str(project_id), safe=""),
            format_=quote(str(format_), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | HTTPValidationError | None:
    if response.status_code == 201:
        response_201 = response.json()
        return response_201

    if response.status_code == 422:
        response_422 = HTTPValidationError.from_dict(response.json())

        return response_422

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | HTTPValidationError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    project_id: UUID,
    format_: CreateCrossSectionLinesProjectsProjectIdCrossSectionsLinesFormatPostFormat,
    *,
    client: AuthenticatedClient,
    cross_section_ids: list[UUID] | Unset = UNSET,
) -> Response[Any | HTTPValidationError]:
    """Create Cross Section Lines

     Get a dxf file or shapefile bundle containing the cross-section lines

    Args:
        project_id (UUID):
        format_ (CreateCrossSectionLinesProjectsProjectIdCrossSectionsLinesFormatPostFormat):
        cross_section_ids (list[UUID] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        format_=format_,
        cross_section_ids=cross_section_ids,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    project_id: UUID,
    format_: CreateCrossSectionLinesProjectsProjectIdCrossSectionsLinesFormatPostFormat,
    *,
    client: AuthenticatedClient,
    cross_section_ids: list[UUID] | Unset = UNSET,
) -> Any | HTTPValidationError | None:
    """Create Cross Section Lines

     Get a dxf file or shapefile bundle containing the cross-section lines

    Args:
        project_id (UUID):
        format_ (CreateCrossSectionLinesProjectsProjectIdCrossSectionsLinesFormatPostFormat):
        cross_section_ids (list[UUID] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | HTTPValidationError
    """

    return sync_detailed(
        project_id=project_id,
        format_=format_,
        client=client,
        cross_section_ids=cross_section_ids,
    ).parsed


async def asyncio_detailed(
    project_id: UUID,
    format_: CreateCrossSectionLinesProjectsProjectIdCrossSectionsLinesFormatPostFormat,
    *,
    client: AuthenticatedClient,
    cross_section_ids: list[UUID] | Unset = UNSET,
) -> Response[Any | HTTPValidationError]:
    """Create Cross Section Lines

     Get a dxf file or shapefile bundle containing the cross-section lines

    Args:
        project_id (UUID):
        format_ (CreateCrossSectionLinesProjectsProjectIdCrossSectionsLinesFormatPostFormat):
        cross_section_ids (list[UUID] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        format_=format_,
        cross_section_ids=cross_section_ids,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    project_id: UUID,
    format_: CreateCrossSectionLinesProjectsProjectIdCrossSectionsLinesFormatPostFormat,
    *,
    client: AuthenticatedClient,
    cross_section_ids: list[UUID] | Unset = UNSET,
) -> Any | HTTPValidationError | None:
    """Create Cross Section Lines

     Get a dxf file or shapefile bundle containing the cross-section lines

    Args:
        project_id (UUID):
        format_ (CreateCrossSectionLinesProjectsProjectIdCrossSectionsLinesFormatPostFormat):
        cross_section_ids (list[UUID] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | HTTPValidationError
    """

    return (
        await asyncio_detailed(
            project_id=project_id,
            format_=format_,
            client=client,
            cross_section_ids=cross_section_ids,
        )
    ).parsed

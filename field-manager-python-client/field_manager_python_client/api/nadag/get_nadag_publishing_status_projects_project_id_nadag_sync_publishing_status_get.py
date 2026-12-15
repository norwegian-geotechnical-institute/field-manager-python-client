from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.nadag_project_status import NadagProjectStatus
from ...types import Response


def _get_kwargs(
    project_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/projects/{project_id}/nadag_sync/publishing_status".format(
            project_id=quote(str(project_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HTTPValidationError | NadagProjectStatus | None:
    if response.status_code == 200:
        response_200 = NadagProjectStatus.from_dict(response.json())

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
) -> Response[HTTPValidationError | NadagProjectStatus]:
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
) -> Response[HTTPValidationError | NadagProjectStatus]:
    """Get Nadag Publishing Status

     Get the project's publishing status in NADAG, fetched live from NADAG's validation endpoint.

    When the status cannot be fetched, publishing_status, errors and warnings are null and
    status_unavailable_reason says why:
    - NEVER_UPLOADED: the project has never been successfully uploaded to NADAG.
    - MISSING_NADAG_USER: the user has no NADAG user id to query NADAG with.
    - NOT_FOUND_OR_NO_ACCESS: NADAG returned 404. NADAG gives 404 both when the project does not exist
    there and when
      it was uploaded from a NADAG organization the user does not belong to.

    last_successful_upload_at comes from our own sync history and is set whenever the project has been
    uploaded.
    If NADAG responds with anything other than 200 or 404, NADAG's status code and message are returned.

    Args:
        project_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | NadagProjectStatus]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    project_id: UUID,
    *,
    client: AuthenticatedClient,
) -> HTTPValidationError | NadagProjectStatus | None:
    """Get Nadag Publishing Status

     Get the project's publishing status in NADAG, fetched live from NADAG's validation endpoint.

    When the status cannot be fetched, publishing_status, errors and warnings are null and
    status_unavailable_reason says why:
    - NEVER_UPLOADED: the project has never been successfully uploaded to NADAG.
    - MISSING_NADAG_USER: the user has no NADAG user id to query NADAG with.
    - NOT_FOUND_OR_NO_ACCESS: NADAG returned 404. NADAG gives 404 both when the project does not exist
    there and when
      it was uploaded from a NADAG organization the user does not belong to.

    last_successful_upload_at comes from our own sync history and is set whenever the project has been
    uploaded.
    If NADAG responds with anything other than 200 or 404, NADAG's status code and message are returned.

    Args:
        project_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | NadagProjectStatus
    """

    return sync_detailed(
        project_id=project_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    project_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[HTTPValidationError | NadagProjectStatus]:
    """Get Nadag Publishing Status

     Get the project's publishing status in NADAG, fetched live from NADAG's validation endpoint.

    When the status cannot be fetched, publishing_status, errors and warnings are null and
    status_unavailable_reason says why:
    - NEVER_UPLOADED: the project has never been successfully uploaded to NADAG.
    - MISSING_NADAG_USER: the user has no NADAG user id to query NADAG with.
    - NOT_FOUND_OR_NO_ACCESS: NADAG returned 404. NADAG gives 404 both when the project does not exist
    there and when
      it was uploaded from a NADAG organization the user does not belong to.

    last_successful_upload_at comes from our own sync history and is set whenever the project has been
    uploaded.
    If NADAG responds with anything other than 200 or 404, NADAG's status code and message are returned.

    Args:
        project_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | NadagProjectStatus]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    project_id: UUID,
    *,
    client: AuthenticatedClient,
) -> HTTPValidationError | NadagProjectStatus | None:
    """Get Nadag Publishing Status

     Get the project's publishing status in NADAG, fetched live from NADAG's validation endpoint.

    When the status cannot be fetched, publishing_status, errors and warnings are null and
    status_unavailable_reason says why:
    - NEVER_UPLOADED: the project has never been successfully uploaded to NADAG.
    - MISSING_NADAG_USER: the user has no NADAG user id to query NADAG with.
    - NOT_FOUND_OR_NO_ACCESS: NADAG returned 404. NADAG gives 404 both when the project does not exist
    there and when
      it was uploaded from a NADAG organization the user does not belong to.

    last_successful_upload_at comes from our own sync history and is set whenever the project has been
    uploaded.
    If NADAG responds with anything other than 200 or 404, NADAG's status code and message are returned.

    Args:
        project_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | NadagProjectStatus
    """

    return (
        await asyncio_detailed(
            project_id=project_id,
            client=client,
        )
    ).parsed

from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.export import Export
from ...models.http_validation_error import HTTPValidationError
from ...types import Response


def _get_kwargs(
    project_id: UUID,
    *,
    body: Export,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/projects/{project_id}/export".format(
            project_id=quote(str(project_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | HTTPValidationError | None:
    if response.status_code == 200:
        response_200 = response.json()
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
) -> Response[Any | HTTPValidationError]:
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
    body: Export,
) -> Response[Any | HTTPValidationError]:
    """Export

     Endpoint for exporting project data.

    Supported **export_type**:

    - **LocationCSV**: Download CSV file with key location information (onshore format).
    - **LocationGeoJSON**: Download GeoJSON files.
    - **LocationKOF**: Download KOF files.
    - **LocationLAS**: Download LAS files.
    - **LocationPXY**: Download PXY files.
    - **LocationXLS**: Download Excel file with key location information (onshore format).
    - **MethodDXF**: Download DXF files for all methods in a Zip file.
    - **MethodFiles**: Download all original uploaded source data files.
    - **MethodSND**: Download SND files for all methods in a Zip file.
    - **MethodXLS**: Download Excel file with method data (offshore format).
    - **ProjectFiles**: Download files, with ID listed in the file_ids, in a Zip file.

    **method_status_ids**: Filter methods by status. Only return specified statuses. Empty list means
    all statuses.

    **method_type_ids**: Filter methods by type. Only return specified method types. Empty list means
    all types.

    **method_conducted_from**: Optional filter. Only return methods conducted after this time.

    **method_conducted_to**: Optional filter. Only return methods conducted before (this time + one
    day).

    **updated_after**: Optional filter.
                       Only return locations that has any data modified after this time
                       (include changes to any of its methods). Only implemented MethodDXF export for
    now.

    **min_x, min_y, max_x, max_y**: Optional filters. Only implemented MethodDXF export for now. Must be
    values in
                                   the project's coordinate system.

    Args:
        project_id (UUID):
        body (Export):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError]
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
    body: Export,
) -> Any | HTTPValidationError | None:
    """Export

     Endpoint for exporting project data.

    Supported **export_type**:

    - **LocationCSV**: Download CSV file with key location information (onshore format).
    - **LocationGeoJSON**: Download GeoJSON files.
    - **LocationKOF**: Download KOF files.
    - **LocationLAS**: Download LAS files.
    - **LocationPXY**: Download PXY files.
    - **LocationXLS**: Download Excel file with key location information (onshore format).
    - **MethodDXF**: Download DXF files for all methods in a Zip file.
    - **MethodFiles**: Download all original uploaded source data files.
    - **MethodSND**: Download SND files for all methods in a Zip file.
    - **MethodXLS**: Download Excel file with method data (offshore format).
    - **ProjectFiles**: Download files, with ID listed in the file_ids, in a Zip file.

    **method_status_ids**: Filter methods by status. Only return specified statuses. Empty list means
    all statuses.

    **method_type_ids**: Filter methods by type. Only return specified method types. Empty list means
    all types.

    **method_conducted_from**: Optional filter. Only return methods conducted after this time.

    **method_conducted_to**: Optional filter. Only return methods conducted before (this time + one
    day).

    **updated_after**: Optional filter.
                       Only return locations that has any data modified after this time
                       (include changes to any of its methods). Only implemented MethodDXF export for
    now.

    **min_x, min_y, max_x, max_y**: Optional filters. Only implemented MethodDXF export for now. Must be
    values in
                                   the project's coordinate system.

    Args:
        project_id (UUID):
        body (Export):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | HTTPValidationError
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
    body: Export,
) -> Response[Any | HTTPValidationError]:
    """Export

     Endpoint for exporting project data.

    Supported **export_type**:

    - **LocationCSV**: Download CSV file with key location information (onshore format).
    - **LocationGeoJSON**: Download GeoJSON files.
    - **LocationKOF**: Download KOF files.
    - **LocationLAS**: Download LAS files.
    - **LocationPXY**: Download PXY files.
    - **LocationXLS**: Download Excel file with key location information (onshore format).
    - **MethodDXF**: Download DXF files for all methods in a Zip file.
    - **MethodFiles**: Download all original uploaded source data files.
    - **MethodSND**: Download SND files for all methods in a Zip file.
    - **MethodXLS**: Download Excel file with method data (offshore format).
    - **ProjectFiles**: Download files, with ID listed in the file_ids, in a Zip file.

    **method_status_ids**: Filter methods by status. Only return specified statuses. Empty list means
    all statuses.

    **method_type_ids**: Filter methods by type. Only return specified method types. Empty list means
    all types.

    **method_conducted_from**: Optional filter. Only return methods conducted after this time.

    **method_conducted_to**: Optional filter. Only return methods conducted before (this time + one
    day).

    **updated_after**: Optional filter.
                       Only return locations that has any data modified after this time
                       (include changes to any of its methods). Only implemented MethodDXF export for
    now.

    **min_x, min_y, max_x, max_y**: Optional filters. Only implemented MethodDXF export for now. Must be
    values in
                                   the project's coordinate system.

    Args:
        project_id (UUID):
        body (Export):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError]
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
    body: Export,
) -> Any | HTTPValidationError | None:
    """Export

     Endpoint for exporting project data.

    Supported **export_type**:

    - **LocationCSV**: Download CSV file with key location information (onshore format).
    - **LocationGeoJSON**: Download GeoJSON files.
    - **LocationKOF**: Download KOF files.
    - **LocationLAS**: Download LAS files.
    - **LocationPXY**: Download PXY files.
    - **LocationXLS**: Download Excel file with key location information (onshore format).
    - **MethodDXF**: Download DXF files for all methods in a Zip file.
    - **MethodFiles**: Download all original uploaded source data files.
    - **MethodSND**: Download SND files for all methods in a Zip file.
    - **MethodXLS**: Download Excel file with method data (offshore format).
    - **ProjectFiles**: Download files, with ID listed in the file_ids, in a Zip file.

    **method_status_ids**: Filter methods by status. Only return specified statuses. Empty list means
    all statuses.

    **method_type_ids**: Filter methods by type. Only return specified method types. Empty list means
    all types.

    **method_conducted_from**: Optional filter. Only return methods conducted after this time.

    **method_conducted_to**: Optional filter. Only return methods conducted before (this time + one
    day).

    **updated_after**: Optional filter.
                       Only return locations that has any data modified after this time
                       (include changes to any of its methods). Only implemented MethodDXF export for
    now.

    **min_x, min_y, max_x, max_y**: Optional filters. Only implemented MethodDXF export for now. Must be
    values in
                                   the project's coordinate system.

    Args:
        project_id (UUID):
        body (Export):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | HTTPValidationError
    """

    return (
        await asyncio_detailed(
            project_id=project_id,
            client=client,
            body=body,
        )
    ).parsed

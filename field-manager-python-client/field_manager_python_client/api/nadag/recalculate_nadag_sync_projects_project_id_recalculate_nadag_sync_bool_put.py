from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.method_status_enum import MethodStatusEnum
from ...types import UNSET, Response, Unset


def _get_kwargs(
    project_id: UUID,
    *,
    dry_run: bool | Unset = False,
    require_method_data: bool | Unset = False,
    method_status_ids: list[MethodStatusEnum] | None | Unset = UNSET,
    fall_back_to_updated_at: bool | Unset = False,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["dry_run"] = dry_run

    params["require_method_data"] = require_method_data

    json_method_status_ids: list[int] | None | Unset
    if isinstance(method_status_ids, Unset):
        json_method_status_ids = UNSET
    elif isinstance(method_status_ids, list):
        json_method_status_ids = []
        for method_status_ids_type_0_item_data in method_status_ids:
            method_status_ids_type_0_item = method_status_ids_type_0_item_data.value
            json_method_status_ids.append(method_status_ids_type_0_item)

    else:
        json_method_status_ids = method_status_ids
    params["method_status_ids"] = json_method_status_ids

    params["fall_back_to_updated_at"] = fall_back_to_updated_at

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/projects/{project_id}/recalculate_nadag_sync_bool".format(
            project_id=quote(str(project_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HTTPValidationError | None | UUID | None:
    if response.status_code == 200:

        def _parse_response_200(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                response_200_type_0 = UUID(data)

                return response_200_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        response_200 = _parse_response_200(response.json())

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
) -> Response[HTTPValidationError | None | UUID]:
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
    dry_run: bool | Unset = False,
    require_method_data: bool | Unset = False,
    method_status_ids: list[MethodStatusEnum] | None | Unset = UNSET,
    fall_back_to_updated_at: bool | Unset = False,
) -> Response[HTTPValidationError | None | UUID]:
    """Recalculate Nadag Sync

     Recalculate project.sync_with_nadag flag for an NGF project. Requires organization admin or
    application admin.
    Projects whose organization has NADAG sync disabled are returned unchanged.
    A project qualifies for NADAG sync if it has
    - a NADAG-supported method that is not voided
    - the method has conducted_at from 2025-01-01 00:00 Europe/Oslo up to and including now (future
    dates do
    not qualify). Methods without conducted_at do not qualify, unless `fall_back_to_updated_at=true`, in
    which case
    updated_at is used instead.
    - if `require_method_data=true`: the method has at least one method data row. Method types without
    method data
    (SA, CD, RO) are not affected by this check.
    - if `method_status_ids` is given: the method has one of these statuses (e.g. `method_status_ids=5`
    for approved).
    Existing project flags are overwritten with the current eligibility result. This does not submit
    data to NADAG.

    Use `PUT /projects/{project_id}/set_nadag_sync_bool` to set the flag explicitly instead of
    evaluating the methods.

    With `dry_run=true` nothing is written to the database.

    Returns the method_id of a method that qualifies the project (the reason for sync_with_nadag=true),
    or null if no
    method qualifies.

    Args:
        project_id (UUID):
        dry_run (bool | Unset): If true, return the project with the recalculated flag without
            saving the change. Default: False.
        require_method_data (bool | Unset): If true, a method only qualifies if it has method data
            (for method types with data). Default: False.
        method_status_ids (list[MethodStatusEnum] | None | Unset): If given, only methods with one
            of these statuses qualify. Voided methods never qualify.
        fall_back_to_updated_at (bool | Unset): If true, a method without conducted_at is
            evaluated using its updated_at instead of not qualifying. Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | None | UUID]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        dry_run=dry_run,
        require_method_data=require_method_data,
        method_status_ids=method_status_ids,
        fall_back_to_updated_at=fall_back_to_updated_at,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    project_id: UUID,
    *,
    client: AuthenticatedClient,
    dry_run: bool | Unset = False,
    require_method_data: bool | Unset = False,
    method_status_ids: list[MethodStatusEnum] | None | Unset = UNSET,
    fall_back_to_updated_at: bool | Unset = False,
) -> HTTPValidationError | None | UUID | None:
    """Recalculate Nadag Sync

     Recalculate project.sync_with_nadag flag for an NGF project. Requires organization admin or
    application admin.
    Projects whose organization has NADAG sync disabled are returned unchanged.
    A project qualifies for NADAG sync if it has
    - a NADAG-supported method that is not voided
    - the method has conducted_at from 2025-01-01 00:00 Europe/Oslo up to and including now (future
    dates do
    not qualify). Methods without conducted_at do not qualify, unless `fall_back_to_updated_at=true`, in
    which case
    updated_at is used instead.
    - if `require_method_data=true`: the method has at least one method data row. Method types without
    method data
    (SA, CD, RO) are not affected by this check.
    - if `method_status_ids` is given: the method has one of these statuses (e.g. `method_status_ids=5`
    for approved).
    Existing project flags are overwritten with the current eligibility result. This does not submit
    data to NADAG.

    Use `PUT /projects/{project_id}/set_nadag_sync_bool` to set the flag explicitly instead of
    evaluating the methods.

    With `dry_run=true` nothing is written to the database.

    Returns the method_id of a method that qualifies the project (the reason for sync_with_nadag=true),
    or null if no
    method qualifies.

    Args:
        project_id (UUID):
        dry_run (bool | Unset): If true, return the project with the recalculated flag without
            saving the change. Default: False.
        require_method_data (bool | Unset): If true, a method only qualifies if it has method data
            (for method types with data). Default: False.
        method_status_ids (list[MethodStatusEnum] | None | Unset): If given, only methods with one
            of these statuses qualify. Voided methods never qualify.
        fall_back_to_updated_at (bool | Unset): If true, a method without conducted_at is
            evaluated using its updated_at instead of not qualifying. Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | None | UUID
    """

    return sync_detailed(
        project_id=project_id,
        client=client,
        dry_run=dry_run,
        require_method_data=require_method_data,
        method_status_ids=method_status_ids,
        fall_back_to_updated_at=fall_back_to_updated_at,
    ).parsed


async def asyncio_detailed(
    project_id: UUID,
    *,
    client: AuthenticatedClient,
    dry_run: bool | Unset = False,
    require_method_data: bool | Unset = False,
    method_status_ids: list[MethodStatusEnum] | None | Unset = UNSET,
    fall_back_to_updated_at: bool | Unset = False,
) -> Response[HTTPValidationError | None | UUID]:
    """Recalculate Nadag Sync

     Recalculate project.sync_with_nadag flag for an NGF project. Requires organization admin or
    application admin.
    Projects whose organization has NADAG sync disabled are returned unchanged.
    A project qualifies for NADAG sync if it has
    - a NADAG-supported method that is not voided
    - the method has conducted_at from 2025-01-01 00:00 Europe/Oslo up to and including now (future
    dates do
    not qualify). Methods without conducted_at do not qualify, unless `fall_back_to_updated_at=true`, in
    which case
    updated_at is used instead.
    - if `require_method_data=true`: the method has at least one method data row. Method types without
    method data
    (SA, CD, RO) are not affected by this check.
    - if `method_status_ids` is given: the method has one of these statuses (e.g. `method_status_ids=5`
    for approved).
    Existing project flags are overwritten with the current eligibility result. This does not submit
    data to NADAG.

    Use `PUT /projects/{project_id}/set_nadag_sync_bool` to set the flag explicitly instead of
    evaluating the methods.

    With `dry_run=true` nothing is written to the database.

    Returns the method_id of a method that qualifies the project (the reason for sync_with_nadag=true),
    or null if no
    method qualifies.

    Args:
        project_id (UUID):
        dry_run (bool | Unset): If true, return the project with the recalculated flag without
            saving the change. Default: False.
        require_method_data (bool | Unset): If true, a method only qualifies if it has method data
            (for method types with data). Default: False.
        method_status_ids (list[MethodStatusEnum] | None | Unset): If given, only methods with one
            of these statuses qualify. Voided methods never qualify.
        fall_back_to_updated_at (bool | Unset): If true, a method without conducted_at is
            evaluated using its updated_at instead of not qualifying. Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | None | UUID]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        dry_run=dry_run,
        require_method_data=require_method_data,
        method_status_ids=method_status_ids,
        fall_back_to_updated_at=fall_back_to_updated_at,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    project_id: UUID,
    *,
    client: AuthenticatedClient,
    dry_run: bool | Unset = False,
    require_method_data: bool | Unset = False,
    method_status_ids: list[MethodStatusEnum] | None | Unset = UNSET,
    fall_back_to_updated_at: bool | Unset = False,
) -> HTTPValidationError | None | UUID | None:
    """Recalculate Nadag Sync

     Recalculate project.sync_with_nadag flag for an NGF project. Requires organization admin or
    application admin.
    Projects whose organization has NADAG sync disabled are returned unchanged.
    A project qualifies for NADAG sync if it has
    - a NADAG-supported method that is not voided
    - the method has conducted_at from 2025-01-01 00:00 Europe/Oslo up to and including now (future
    dates do
    not qualify). Methods without conducted_at do not qualify, unless `fall_back_to_updated_at=true`, in
    which case
    updated_at is used instead.
    - if `require_method_data=true`: the method has at least one method data row. Method types without
    method data
    (SA, CD, RO) are not affected by this check.
    - if `method_status_ids` is given: the method has one of these statuses (e.g. `method_status_ids=5`
    for approved).
    Existing project flags are overwritten with the current eligibility result. This does not submit
    data to NADAG.

    Use `PUT /projects/{project_id}/set_nadag_sync_bool` to set the flag explicitly instead of
    evaluating the methods.

    With `dry_run=true` nothing is written to the database.

    Returns the method_id of a method that qualifies the project (the reason for sync_with_nadag=true),
    or null if no
    method qualifies.

    Args:
        project_id (UUID):
        dry_run (bool | Unset): If true, return the project with the recalculated flag without
            saving the change. Default: False.
        require_method_data (bool | Unset): If true, a method only qualifies if it has method data
            (for method types with data). Default: False.
        method_status_ids (list[MethodStatusEnum] | None | Unset): If given, only methods with one
            of these statuses qualify. Voided methods never qualify.
        fall_back_to_updated_at (bool | Unset): If true, a method without conducted_at is
            evaluated using its updated_at instead of not qualifying. Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | None | UUID
    """

    return (
        await asyncio_detailed(
            project_id=project_id,
            client=client,
            dry_run=dry_run,
            require_method_data=require_method_data,
            method_status_ids=method_status_ids,
            fall_back_to_updated_at=fall_back_to_updated_at,
        )
    ).parsed

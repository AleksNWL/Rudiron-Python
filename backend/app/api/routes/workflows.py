from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query
from fastapi.responses import JSONResponse

from app.api.dependencies import (
    CurrentUser,
    get_create_workflow_use_case,
    get_delete_workflow_use_case,
    get_get_workflow_use_case,
    get_list_workflows_use_case,
    get_patch_workflow_use_case,
    get_update_workflow_use_case,
)
from app.schemas.pagination import PaginatedResponse
from app.schemas.workflow import (
    WorkflowCreateRequest,
    WorkflowListItem,
    WorkflowPatchRequest,
    WorkflowRead,
    WorkflowUpdate,
)
from app.use_cases.exceptions import UseCaseError
from app.use_cases.workflows.create_workflow import CreateWorkflowUseCase
from app.use_cases.workflows.delete_workflow import DeleteWorkflowUseCase
from app.use_cases.workflows.get_workflow import GetWorkflowUseCase
from app.use_cases.workflows.list_workflows import ListWorkflowsUseCase
from app.use_cases.workflows.patch_workflow import PatchWorkflowUseCase
from app.use_cases.workflows.update_workflow import UpdateWorkflowUseCase

router = APIRouter(prefix="/workflows", tags=["workflows"])


@router.get("", response_model=PaginatedResponse[WorkflowListItem], response_model_by_alias=True)
async def list_workflows(
    current_user: CurrentUser,
    use_case: Annotated[ListWorkflowsUseCase, Depends(get_list_workflows_use_case)],
    page: int = Query(default=1),
    limit: int = Query(default=15),
) -> PaginatedResponse[WorkflowListItem]:
    workflows, pagination = await use_case.execute(
        user_id=current_user.id,
        page=page,
        limit=limit,
    )
    return PaginatedResponse(
        data=[WorkflowListItem.model_validate(workflow) for workflow in workflows],
        pagination=pagination,
    )


@router.post("", response_model=WorkflowRead, response_model_by_alias=True)
async def create_workflow(
    body: WorkflowCreateRequest,
    current_user: CurrentUser,
    use_case: Annotated[CreateWorkflowUseCase, Depends(get_create_workflow_use_case)],
) -> WorkflowRead | JSONResponse:
    try:
        workflow = await use_case.execute(
            user_id=current_user.id,
            name=body.name,
            description=body.description,
            blocks=body.blocks,
            transform=body.transform,
            liked=body.liked,
            show_tour=body.show_tour,
        )
        return WorkflowRead.model_validate(workflow)
    except UseCaseError as error:
        return JSONResponse({"error": error.message}, status_code=error.status_code)


@router.get("/{workflow_id}", response_model=WorkflowRead, response_model_by_alias=True)
async def get_workflow(
    workflow_id: str,
    current_user: CurrentUser,
    use_case: Annotated[GetWorkflowUseCase, Depends(get_get_workflow_use_case)],
) -> WorkflowRead | JSONResponse:
    try:
        workflow = await use_case.execute(
            workflow_id=workflow_id,
            user_id=current_user.id,
        )
        return WorkflowRead.model_validate(workflow)
    except UseCaseError as error:
        return JSONResponse({"error": error.message}, status_code=error.status_code)


@router.put("/{workflow_id}", response_model=WorkflowRead, response_model_by_alias=True)
async def update_workflow(
    workflow_id: str,
    body: WorkflowUpdate,
    current_user: CurrentUser,
    use_case: Annotated[UpdateWorkflowUseCase, Depends(get_update_workflow_use_case)],
) -> WorkflowRead | JSONResponse:
    try:
        workflow = await use_case.execute(
            workflow_id=workflow_id,
            user_id=current_user.id,
            name=body.name,
            description=body.description,
            blocks=body.blocks,
            transform=body.transform,
            liked=body.liked,
            show_tour=body.show_tour,
            provided_fields=body.model_fields_set,
        )
        return WorkflowRead.model_validate(workflow)
    except UseCaseError as error:
        return JSONResponse({"error": error.message}, status_code=error.status_code)


@router.delete("/{workflow_id}", status_code=204)
async def delete_workflow(
    workflow_id: str,
    current_user: CurrentUser,
    use_case: Annotated[DeleteWorkflowUseCase, Depends(get_delete_workflow_use_case)],
) -> None:
    try:
        await use_case.execute(workflow_id=workflow_id, user_id=current_user.id)
    except UseCaseError as error:
        raise HTTPException(status_code=error.status_code, detail=error.message) from error


@router.patch("/{workflow_id}", response_model=WorkflowRead, response_model_by_alias=True)
async def patch_workflow(
    workflow_id: str,
    body: WorkflowPatchRequest,
    current_user: CurrentUser,
    use_case: Annotated[PatchWorkflowUseCase, Depends(get_patch_workflow_use_case)],
) -> WorkflowRead | JSONResponse:
    try:
        workflow = await use_case.execute(
            workflow_id=workflow_id,
            user_id=current_user.id,
            name=body.name,
            liked=body.liked,
            show_tour=body.show_tour,
            provided_fields=body.model_fields_set,
        )
        return WorkflowRead.model_validate(workflow)
    except UseCaseError as error:
        return JSONResponse({"error": error.message}, status_code=error.status_code)

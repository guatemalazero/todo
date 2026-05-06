from fastapi.routing import APIRouter

from api.schemas.task import TaskSchema, TaskUpdateSchema
from domain.dtos.task import TaskDTO, TaskFilterDTO
from deps import uow

router = APIRouter(prefix='/crud', tags=['CRUD'])

@router.post('/create_task')
async def _(
    data: TaskSchema ,
    uow: uow
):
    task_id = await uow.tasks.create_task(data = data.model_dump())
    await uow.commit()

    return task_id

@router.get('/task/{id}')
async def _(
    id: str,
    uow: uow
):
    filters = TaskFilterDTO(id=id)
    task = await uow.tasks.read_task(filters.to_dict_filters())

    return {
        'task_id': task
    }

@router.get('/tasks')
async def _(
    uow: uow
):
    filters = TaskFilterDTO()
    tasks = await uow.tasks.read_tasks(filters.to_dict_filters())

    return {
        'tasks': tasks
    }

@router.patch('/update_task/{id}')
async def _(
    data: TaskUpdateSchema,
    id: str,
    uow: uow
):
    await uow.tasks.update_task(id = id, values=data.model_dump(exclude_none=True))
    await uow.commit()

    return {
        'status': 'OK'
    }

@router.delete('/delete_task/{id}')
async def _(
    id: str,
    uow: uow
):
    await uow.tasks.delete_task(id = id)
    await uow.commit()

    return {
        'status': 'OK'
    }

from dataclasses import dataclass

@dataclass
class Task:
    id: int
    description: str
    is_completed: bool

def get_task_by_id(items: list[Task], lookup_id: int) -> Task | None:
    for task in items:
        if task.id == lookup_id:
            return task

    return None

def delete_task_by_id(items: list[Task], lookup_id: int) -> None:
    task_curr = get_task_by_id(items, lookup_id)
    if not task_curr:
        raise ValueError('Invalid task id.')
    items.remove(task_curr)

def format_tasks(items: list[Task]) -> list[str]:
    return [f'[{'X' if task.is_completed else ' '}] Task {task.id}: {task.description}' for task in items]

def get_last_task_id(tasks: list[Task]) -> int:
    return tasks[-1].id if len(tasks) else 0
from typing import ClassVar

from task import Task, get_task_by_id
from command.base import BaseCommand
from command.types import TypeInputArgsDef, TypeInputArgs, TypeLogger

class CompleteCommand(BaseCommand):
    id: ClassVar[int] = 3
    code: ClassVar[str] ='COMPLETE'
    desc: ClassVar[str] = 'Mark todo items complete from the list .'
    input_args_def: ClassVar[TypeInputArgsDef] = [{ 'code': 'task', 'type': int, 'query': 'Please provide task id.', }]

    @classmethod
    def execute(cls, items: list[Task], input_args: TypeInputArgs, logger: TypeLogger) -> None:
        if not items:
            logger('Task list is empty.')
            return

        # task_id = cls.input_args_def[0]['type'](input_args[0][cls.input_args_def[0]['code']])

        task_id = None
        for args_def, args in zip(cls.input_args_def, input_args):
            task_id = args_def['type'](args[args_def['code']])

        task_target = get_task_by_id(items, task_id)
        if not task_target:
            raise ValueError('Invalid task id.')

        task_target.is_completed = True
        logger(f'Task {task_id} has been marked as complete.')
from typing import ClassVar

from task import Task, get_last_task_id
from command.base import BaseCommand
from command.types import TypeInputArgsDef, TypeInputArgs, TypeLogger

class AddCommand(BaseCommand):
    id: ClassVar[int] = 1
    code: ClassVar[str] ='ADD'
    desc: ClassVar[str] = 'Add new todo.'
    input_args_def: ClassVar[TypeInputArgsDef] = [{ 'query': 'Enter task description: ', 'type': str, 'code': 'task' }]

    @classmethod
    def execute(cls, items: list[Task], input_args: TypeInputArgs, logger: TypeLogger) -> None:
        # task = cls.input_args_def[0]['type'](input_args[0][cls.input_args_def[0]['code']])

        task = None
        for args_def, args in zip(cls.input_args_def, input_args):
            task = args_def['type'](args[args_def['code']])

        task_id = get_last_task_id(items)
        items.append(Task(task_id + 1, task, False))
        logger('Task added.')
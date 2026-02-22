from typing import ClassVar

from task import Task, delete_task_by_id
from command.base import BaseCommand
from command.types import TypeInputArgsDef, TypeInputArgs, TypeLogger


class DeleteCommand(BaseCommand):
    id: ClassVar[int] = 4
    code: ClassVar[str] ='DELETE'
    desc: ClassVar[str] = 'Delete todo item from the list .'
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

        delete_task_by_id(items, task_id)
        logger('Task removed from the list.')
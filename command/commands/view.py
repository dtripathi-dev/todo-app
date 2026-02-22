from typing import ClassVar

from task import Task, format_tasks
from command.base import BaseCommand
from command.types import TypeInputArgsDef, TypeInputArgs, TypeLogger

class ViewCommand(BaseCommand):
    id: ClassVar[int] = 2
    code: ClassVar[str] ='VIEW'
    desc: ClassVar[str] = 'View all todo items.'
    input_args_def: ClassVar[TypeInputArgsDef] = []

    @classmethod
    def execute(cls, items: list[Task], input_args: TypeInputArgs, logger: TypeLogger) -> None:
        if not items:
            logger('Task list is empty.')
            return
        task_formatted = format_tasks(items)
        for tsk in task_formatted:
            logger(tsk)
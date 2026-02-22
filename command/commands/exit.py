from typing import ClassVar

from task import Task
from command.base import BaseCommand
from command.types import TypeInputArgsDef, TypeInputArgs, TypeLogger

class ExitCommand(BaseCommand):
    id: ClassVar[int] = 5
    code: ClassVar[str] = 'EXIT'
    desc: ClassVar[str] = 'Exit the todo app.'
    input_args_def: ClassVar[TypeInputArgsDef] = []

    @classmethod
    def execute(cls, items: list[Task], input_args: TypeInputArgs, logger: TypeLogger) -> None:
        # NO_OP
        return None
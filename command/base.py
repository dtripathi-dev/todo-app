import inspect
from abc import ABC, abstractmethod
from typing import ClassVar

from task import Task
from command.registry import CommandRegistry
from command.types import TypeInputArgsDef, TypeInputArgs, TypeLogger

class BaseCommand(ABC):

    id: ClassVar[int]
    code: ClassVar[str]
    desc: ClassVar[str]
    input_args_def: ClassVar[TypeInputArgsDef]

    def __init_subclass__(cls: type["BaseCommand"], **kwargs):
        super().__init_subclass__(**kwargs)

        if inspect.isabstract(cls):
            return

        for attr in ('id', 'desc', 'code', 'input_args_def'):
            if attr not in cls.__dict__:
                raise TypeError(f'{cls.__name__} must define class variable "{attr}"')

        CommandRegistry.register(cls.id, cls)

    @classmethod
    def parse_args(cls, raw_args: list[str]) -> TypeInputArgs:

        expected = len(cls.input_args_def)

        if expected == 0:
            return None

        input_args = []
        if len(raw_args) != 1:
            raise ValueError('Add command expects exactly one argument.')
        try:
            task = cls.input_args_def[0]['type'](raw_args[0])
            input_args.append({cls.input_args_def[0]['code']: task})
        except ValueError:
            raise ValueError('Task description must be a valid string.')
        return input_args

    @classmethod
    def parse_inputs(cls) -> TypeInputArgs:

        expected = len(cls.input_args_def)

        if expected == 0:
            return None

        input_args = []
        for arg in cls.input_args_def:
            input_args.append({arg['code']: input(arg['query'])})
        if len(input_args) == 0:
            raise ValueError('Add command missing a task description argument.')
        return input_args

    @classmethod
    @abstractmethod
    def execute(cls, items: list[Task], input_args: TypeInputArgs, logger: TypeLogger) -> None:
        raise NotImplementedError('Must be implemented by the subclass.')
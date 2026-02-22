from typing import Callable
from command import BaseCommand, CommandRegistry
from task import Task

type TypeLogger = Callable[[str], None]
type TypeCmdArgs = list[str]
type TypeHandler = Callable[[list[Task], TypeCmdArgs, TypeLogger], None]

def print_command_list(cmds: list[type[BaseCommand]], logger: TypeLogger) -> None:
    for cmd in cmds:
        logger(f'Type {cmd.id} or {cmd.code}. {cmd.desc}')


def main():

    task_list: list[Task] = []

    while True:
        try:
            print('========== TODO APP =========== ====')
            print_command_list(CommandRegistry.all(), print)

            user_cmd_input = input('Select an option:')
            cmd_code, *raw_args = user_cmd_input.split()

            cmd = CommandRegistry.resolve(cmd_code)

            if cmd is None:
                raise ValueError('Invalid command.')

            if cmd.code == 'EXIT':
                break

            input_args = (cmd.parse_args(raw_args) if len(raw_args) > 0 else cmd.parse_inputs())

            cmd.execute(task_list, input_args, print)

        except ValueError as e:
            print('Try again. Error: ', e)


if __name__ == '__main__':
    main()

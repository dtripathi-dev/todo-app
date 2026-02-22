from typing import TYPE_CHECKING, ClassVar

if TYPE_CHECKING:
    from command.base import BaseCommand


class CommandRegistry:
    _registry_by_id: ClassVar[dict[int, type["BaseCommand"]]] = {}
    _registry_by_code: ClassVar[dict[str, type["BaseCommand"]]] = {}

    @classmethod
    def register(cls, alias: int, cmd_cls: type["BaseCommand"]) -> None:
        cls._registry_by_id[alias] = cmd_cls
        cls._registry_by_code[cmd_cls.code.upper()] = cmd_cls

    @classmethod
    def get(cls, alias: int) -> type["BaseCommand"] | None:
        return cls._registry_by_id.get(alias)

    @classmethod
    def get_by_code(cls, alias_code: str) -> type["BaseCommand"] | None:
        return cls._registry_by_code.get(alias_code.upper())

    @classmethod
    def resolve(cls, alias: str | int) -> type["BaseCommand"] | None:
        return cls.get(int(alias)) if alias.isdigit() else cls.get_by_code(alias)

    @classmethod
    def all(cls) -> list[type["BaseCommand"]]:
        return list(cls._registry_by_id.values())
from typing import Callable

type TypeLogger = Callable[[str], None]
type TypeInputArgs = list[dict[str, str]] | None
type TypeInputArgsDef = list[dict[str,  object | type[Callable]]] | None
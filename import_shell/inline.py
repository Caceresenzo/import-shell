from typing import List, Tuple, Union

from import_shell.imports import load as load_imports


def run_inline(
    code: str,
    package_names: List[Union[str, Tuple[str, str]]],
    no_common: bool = False,
    strict: bool = False,
) -> None:
    locals, _ = load_imports(package_names, no_common, strict)

    exec(code, locals)

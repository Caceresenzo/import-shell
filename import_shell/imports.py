import os
import sys
from typing import Any, Dict, List, Optional, Tuple, Union


def _load(
    imports: Dict[str, Any],
    name: str,
    alias: Optional[str] = None,
    only_aliases: bool = False,
):
    key = alias or name.split(".", 2)[0]
    suffix = f"as {alias}" if alias is not None else ""

    try:
        globals_: Dict[str, Any] = {}
        exec(f"\nimport {name} {suffix}\n", globals_)
        module = globals_[key]
    except (ModuleNotFoundError, NameError) as error:
        print(f"cannot load {name}: {error}", file=sys.stderr)
        module = None

    if not only_aliases:
        imports[key] = module

    if alias is not None:
        imports[alias] = module

    return module


def load_commons():
    imports = {
        "sys": sys,
        "os": os,
    }

    _load(imports, "json")
    _load(imports, "pandas", "pd")
    _load(imports, "numpy", "np")

    return imports


def load_users(
    package_names: List[Union[str, Tuple[str, str]]],
    strict: bool = False,
):
    imports: Dict[str, Any] = {}

    banner = "available imports:\n"
    for package_name in package_names:
        if isinstance(package_name, tuple):
            package_name, alias = package_name
            module = _load(imports, package_name, alias, only_aliases=True)

            display_name = f"{package_name} (as {alias})"
        else:
            module = _load(imports, package_name)

            display_name = package_name

        location = getattr(module, '__path__', module.__name__) if module is not None else None
        banner += f"{display_name}: {location}\n"

    if strict and None in imports.values():
        print("some packages failed to load, exiting...", file=sys.stderr)
        exit(1)

    return imports, banner


def load(
    package_names: List[Union[str, Tuple[str, str]]],
    no_common: bool = False,
    strict: bool = False,
) -> Tuple[Dict[str, Any], str]:
    common = {} if no_common else load_commons()
    user, banner = load_users(package_names, strict)

    locals: Dict[str, Any] = {
        **common,
        **user,
    }

    return locals, banner

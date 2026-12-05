import code
import os
import rlcompleter
from typing import List, Tuple, Union

from import_shell.constants import DEFAULT_HISTORY_FILE_PATH
from import_shell.imports import load as load_imports


def _get_readline():
    if os.name == 'nt':
        import pyreadline3  # pyright: ignore[reportMissingTypeStubs]
        return pyreadline3.Readline()
    else:
        import readline
        return readline


def start_session(
    package_names: List[Union[str, Tuple[str, str]]],
    no_common: bool = False,
    strict: bool = False,
    history_file_path: str = DEFAULT_HISTORY_FILE_PATH
):
    locals, banner = load_imports(package_names, no_common, strict)

    readline = _get_readline()
    readline.set_completer(rlcompleter.Completer(locals).complete)  # pyright: ignore[reportUnknownMemberType]
    readline.parse_and_bind("tab: complete")  # pyright: ignore[reportUnknownMemberType]

    history_file_path = os.path.expanduser(history_file_path)
    if os.path.exists(history_file_path):
        readline.read_history_file(history_file_path)  # pyright: ignore[reportUnknownMemberType]

    console = code.InteractiveConsole(locals)
    console.interact(
        banner=banner,
        exitmsg=""
    )

    readline.write_history_file(history_file_path)  # pyright: ignore[reportUnknownMemberType]

import re
from typing import List, Optional, Tuple, Union

import click

from import_shell.constants import DEFAULT_HISTORY_FILE_PATH
from import_shell.inline import run_inline
from import_shell.interactive import start_session


def _parse(line: str):
    package_names: List[Union[str, Tuple[str, str]]] = []

    for part in line.split(","):
        part = part.strip()
        if not part:
            continue

        if part.endswith(" as"):
            raise click.UsageError(f"invalid import: {part}")

        match = re.match(r"^([\w\.]+)\s+as\s+(\w+)$", part)
        if match:
            package_names.append((match[1], match[2]))
        elif " " in part:
            package_names.extend((
                x.strip()
                for x in part.split()
                if x.strip() != ""
            ))
        else:
            package_names.append(part)

    return package_names


@click.command()
@click.option("--history-file", default=DEFAULT_HISTORY_FILE_PATH)
@click.option("--no-common", is_flag=True)
@click.option("--strict", is_flag=True, help="Enable strict mode for package names.")
@click.option("-c", "code", nargs=1, type=str, help="Code to execute.")
@click.argument("package_names", nargs=-1, type=str)
def cli(
    history_file: str,
    no_common: bool,
    strict: bool,
    code: Optional[str],
    package_names: List[str],
):
    line = " ".join(package_names)
    parsed_package_names = _parse(line)

    if code is not None:
        run_inline(
            code=code,
            package_names=parsed_package_names,
            no_common=no_common,
            strict=strict,
        )
    else:
        start_session(
            package_names=parsed_package_names,
            no_common=no_common,
            strict=strict,
            history_file_path=history_file,
        )

# SPDX-FileCopyrightText: 2022 Hynek Schlawack <hs@ox.cx>
#
# SPDX-License-Identifier: MIT

from __future__ import annotations

from typing import Any

from hatchling.metadata.plugin.interface import MetadataHookInterface
from hatchling.plugin import hookimpl

from ._builder import build_text
from ._config import load_and_validate_config


class FancyReadmeMetadataHook(MetadataHookInterface):
    PLUGIN_NAME = "fancy-pypi-readme"

    def update(self, metadata: dict[str, Any]) -> None:
        """
        Update the project table's metadata.
        """
        pass


@hookimpl
def hatch_register_metadata_hook() -> type[MetadataHookInterface]:
    pass

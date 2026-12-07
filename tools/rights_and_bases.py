import json
from collections.abc import Generator
from pathlib import Path
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "ndpa-2023-reference.json"


class RightsAndBasesTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        data = json.loads(DATA_FILE.read_text(encoding="utf-8"))
        yield self.create_json_message(data)

from collections.abc import Generator
from datetime import datetime, timedelta
from typing import Any
from zoneinfo import ZoneInfo

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

WAT = ZoneInfo("Africa/Lagos")


class BreachDeadlineTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        raw = str(tool_parameters.get("awareness_timestamp", "")).strip()
        dt = datetime.fromisoformat(raw.replace("Z", "+00:00"))
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=WAT)
        aware_wat = dt.astimezone(WAT)
        deadline_wat = aware_wat + timedelta(hours=72)
        result = {
            "awareness_wat": aware_wat.isoformat(),
            "deadline_wat": deadline_wat.isoformat(),
            "deadline_utc": deadline_wat.astimezone(ZoneInfo("UTC")).isoformat(),
            "statutory_basis": "NDPA 2023 Section 40 (72 hours from awareness)",
            "calculator_url": "https://estreat.ng/tools/breach-clock/",
            "notice": "General statutory calculation only, not legal advice.",
        }
        yield self.create_json_message(result)

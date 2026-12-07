import json
from collections.abc import Generator
from pathlib import Path
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "gaid-2025-schedule2-checklist.json"


class CarChecklistTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        data = json.loads(DATA_FILE.read_text(encoding="utf-8"))
        domain = str(tool_parameters.get("domain") or "").strip().lower()
        domains = data.get("domains", [])
        if domain:
            domains = [d for d in domains if domain in str(d.get("id", "")).lower() or domain in str(d.get("title", "")).lower()]
        yield self.create_json_message({
            "version": data.get("version"),
            "domains": domains,
            "guide_url": "https://estreat.ng/guides/ndpc-car-checklist-2027/",
            "notice": "Estreat Solutions Limited is a software company, not a licensed DPCO or law firm.",
        })

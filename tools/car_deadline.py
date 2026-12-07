from collections.abc import Generator
from datetime import date
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

NDPA_ASSENT = date(2023, 6, 12)


class CarDeadlineTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        inc = date.fromisoformat(str(tool_parameters.get("incorporation_date", "")).strip())
        tier = str(tool_parameters.get("tier", "EHL")).strip().upper()
        if tier == "OHL":
            res = {
                "tier": tier,
                "annual_car_required": False,
                "rule": "GAID 2025 Article 7(c): Ordinary-High Level entities renew NDPC registration annually rather than filing an annual CAR.",
            }
        elif inc <= NDPA_ASSENT:
            res = {
                "tier": tier,
                "annual_car_required": True,
                "standing_deadline": "31 March annually (next standing cycle: 2027-03-31)",
                "recommended_dpco_handoff": "Mid-February (4 to 6 weeks before 31 March)",
                "late_penalty": "50% surcharge on statutory filing fee (NGN 100,000 to NGN 1,000,000) under GAID Article 10(9) and Schedule 10",
                "rule": "GAID 2025 Article 10(7)",
            }
        else:
            y = inc.year + (inc.month + 15 - 1) // 12
            m = (inc.month + 15 - 1) % 12 + 1
            first_due = date(y, m, min(inc.day, 28))
            res = {
                "tier": tier,
                "annual_car_required": True,
                "first_car_deadline": first_due.isoformat(),
                "rule": "GAID 2025 Article 10(8) (15 months from establishment for post-12 June 2023 entities)",
            }
        res["calculator_url"] = "https://estreat.ng/tools/car-deadline/"
        res["notice"] = "General statutory reference only. Confirm filing eligibility with a licensed DPCO."
        yield self.create_json_message(res)

# Estreat NDPA 2023 & GAID 2025 Reference (Dify Tool Plugin)

Offline, read-only Dify Tool plugin by **[Estreat Solutions Limited](https://estreat.ng/)** (Lagos, Nigeria) providing deterministic statutory reference tools for Nigeria's **Nigeria Data Protection Act (NDPA) 2023** and **NDPC General Application and Implementation Directive (GAID) 2025**.

## Tools Included

1. **72-Hour NDPA Breach Deadline Calculator (`calculate_ndpa_breach_deadline`):** Computes exact NDPA Section 40 72-hour breach reporting deadlines in West Africa Time (WAT, UTC+1).
2. **GAID 2025 Schedule 2 CAR Checklist (`get_gaid_schedule2_checklist`):** Returns structured Schedule 2 Compliance Audit Return domains and evidence expectations.
3. **CAR Filing Deadline Evaluator (`check_car_filing_deadline`):** Evaluates GAID Article 10(7) (31 March annual filing), Article 10(8) (15 months for newly incorporated entities), and Article 10(9) (50% late penalty).
4. **NDPA Lawful Bases & Data Subject Rights (`lookup_ndpa_rights_and_lawful_bases`):** Returns NDPA Section 25 lawful bases and Part IV (Sections 34 to 38) data subject rights.

## Setup (No Credentials Required)

1. Install the plugin in your Dify workspace or package locally with the Dify CLI (`dify plugin package .`).
2. Add the **Estreat NDPA 2023 & GAID 2025 Reference** tools to any Dify Agent or Workflow node.
3. No API keys, credentials, or external network access are required. All statutory calculations run offline.

## Links and Support

- Website: https://estreat.ng/
- Free 72-Hour Breach Notification Calculator: https://estreat.ng/tools/breach-clock/
- 2027 NDPC CAR Checklist: https://estreat.ng/guides/ndpc-car-checklist-2027/
- Source MCP Server (MIT): https://github.com/NijTeck/estreat-ndpa-mcp
- YouTube Channel: https://www.youtube.com/@EstreatNG
- Contact: hello@estreat.ng | +1 (469) 546-5585

## Regulatory Notice

Estreat Solutions Limited is a software company in Lagos, Nigeria, not a licensed Data Protection Compliance Organisation (DPCO) or law firm. Statutory Compliance Audit Returns must be audited and filed with the NDPC by a licensed DPCO.

## License

MIT License. Copyright (c) 2026 Estreat Solutions Limited.

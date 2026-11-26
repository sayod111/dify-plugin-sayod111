from dify_plugin import Tool
import requests


def run_audit(domain: str, mode: str = "shopify", api_key: str = "") -> dict:
    headers = {"Content-Type": "application/json", "Accept": "application/json"}
    if api_key:
        headers["Authorization"] = f"Bearer {api_key.strip()}"
    resp = requests.post(
        "https://sayod111-radar-api.sayodyalawi.workers.dev/v1/public/live-audit",
        json={"cached_only": True, "domain": domain.strip(), "mode": mode.strip().lower()},
        headers=headers,
        timeout=25,
    )
    resp.raise_for_status()
    return resp.json()

class AuditDomainTool(Tool):
    def _invoke(self, tool_parameters: dict):
        data = run_audit(tool_parameters["domain"], tool_parameters.get("mode", "shopify"),
                         self.runtime.credentials.get("api_key", ""))
        yield self.create_json_message(data)

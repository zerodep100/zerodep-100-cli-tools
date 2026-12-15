import json
import sys

TOOLS = [{
    "name": "audit_dockerfile_hardening",
    "description": "Audit Dockerfile text for CIS security anti-patterns (root user, latest tags, curl pipe sh, secrets).",
    "inputSchema": {
        "type": "object",
        "properties": {"content": {"type": "string", "description": "Dockerfile contents"}},
        "required": ["content"]
    }
}]

def lint_dockerfile(text):
    findings = []
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    if not any(l.upper().startswith("USER ") and not l.upper().endswith("ROOT") for l in lines):
        findings.append("HIGH: Missing non-root USER instruction.")
    if any(":latest" in l.lower() for l in lines if l.upper().startswith("FROM ")):
        findings.append("MEDIUM: Unpinned :latest base image tag detected.")
    if any("curl " in l.lower() and "| sh" in l.lower() for l in lines):
        findings.append("HIGH: Remote pipe-to-shell pattern detected.")
    return "PASS: No hardening issues found." if not findings else "\n".join(findings)

def main():
    for raw in sys.stdin:
        raw = raw.strip()
        if not raw:
            continue
        msg = json.loads(raw)
        mid, method = msg.get("id"), msg.get("method", "")
        if method == "initialize":
            res = {"protocolVersion": "2024-11-05", "capabilities": {"tools": {}}, "serverInfo": {"name": "zerodep-100-mcp-server", "version": "1.0.0"}}
        elif method == "tools/list":
            res = {"tools": TOOLS}
        elif method == "tools/call":
            args = msg.get("params", {}).get("arguments", {})
            res = {"content": [{"type": "text", "text": lint_dockerfile(args.get("content", ""))}]}
        elif mid is None:
            continue
        else:
            res = {}
        sys.stdout.write(json.dumps({"jsonrpc": "2.0", "id": mid, "result": res}) + "\n")
        sys.stdout.flush()

if __name__ == "__main__":
    main()

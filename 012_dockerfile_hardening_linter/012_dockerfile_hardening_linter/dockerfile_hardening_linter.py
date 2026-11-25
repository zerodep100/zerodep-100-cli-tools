import re
import json
from pathlib import Path

class DockerfileLinter:
    def __init__(self, file_path):
        self.file_path = Path(file_path)
        self.content = self.file_path.read_text()
        self.issues = []

    def check_root_user(self):
        if re.search(r'\s*USER\s*root', self.content, re.IGNORECASE):
            self.issues.append("Running as root user.")

    def check_latest_tags(self):
        if re.search(r'FROM\s+[^:]+:latest', self.content, re.IGNORECASE):
            self.issues.append("Using latest tag for base image.")

    def check_embedded_secrets(self):
        if re.search(r'API_KEY=|PASSWORD=|SECRET=|TOKEN=', self.content):
            self.issues.append("Embedded secrets found.")

    def check_add_misuse(self):
        if re.search(r'\s*ADD\s+[^ ]+\s*/', self.content, re.IGNORECASE):
            self.issues.append("Misuse of ADD instruction.")

    def check_missing_healthcheck(self):
        if not re.search(r'\s*HEALTHCHECK', self.content, re.IGNORECASE):
            self.issues.append("Missing HEALTHCHECK instruction.")

    def audit(self):
        self.check_root_user()
        self.check_latest_tags()
        self.check_embedded_secrets()
        self.check_add_misuse()
        self.check_missing_healthcheck()
        return self.issues

def main():
    import sys
    if len(sys.argv) != 2:
        print("Usage: python linter.py <Dockerfile_path>")
        sys.exit(1)

    file_path = sys.argv[1]
    linter = DockerfileLinter(file_path)
    issues = linter.audit()
    if issues:
        print("Issues found:")
        for issue in issues:
            print(f"- {issue}")
    else:
        print("No issues found.")

if __name__ == "__main__":
    main()
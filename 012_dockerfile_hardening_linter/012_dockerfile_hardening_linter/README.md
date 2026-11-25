## Dockerfile & Compose Security Hardening Linter

### Overview
This utility is a zero-dependency Python 3.12 CLI tool designed to audit Dockerfiles for common security issues. It checks for running as root, usage of latest tags, embedded secrets, misuse of the ADD instruction, and the absence of a HEALTHCHECK instruction.

### Features
- **Root User Check**: Identifies if the Dockerfile runs as the root user.
- **Latest Tags Check**: Detects the use of `latest` tags in base images.
- **Embedded Secrets Check**: Searches for common secret patterns in the Dockerfile.
- **ADD Misuse Check**: Flags the misuse of the `ADD` instruction.
- **HEALTHCHECK Check**: Ensures the presence of a `HEALTHCHECK` instruction.

### Usage
To use the linter, run the script from the command line with the path to your Dockerfile as an argument:
```
python linter.py <Dockerfile_path>
```

### Example
```
python linter.py Dockerfile
```

### Output
The script will output a list of issues found in the Dockerfile. If no issues are found, it will print "No issues found."

### Notes
- This tool is designed to be run offline and does not require any external dependencies beyond the Python standard library.
- The tool is case-insensitive for certain checks to ensure comprehensive coverage.

### Contributing
This project is open for contributions. Feel free to submit issues or pull requests to improve the tool.
# APFS Local Snapshot & Clone Space Auditor

## Overview
The APFS Local Snapshot & Clone Space Auditor is a command-line utility written in Python that audits local APFS snapshots and zero-copy clones on macOS systems. It uses the `tmutil` and `diskutil` commands to gather information about snapshots and clones, and generates an XML report detailing the findings.

## Features
- Lists all local APFS snapshots.
- Lists all zero-copy clones.
- Retrieves detailed information about each snapshot and clone.
- Generates an XML report summarizing the audit results.

## Requirements
- macOS operating system.
- Python 3.12 or later.
- No external dependencies; uses only the Python standard library.

## Usage
1. Save the script to a file, e.g., `apfs_snapshot_auditor.py`.
2. Run the script from the command line:
   ```bash
   python3 apfs_snapshot_auditor.py
   ```
3. The script will output an XML report to the console detailing the local APFS snapshots and clones.

## Testing
A comprehensive unittest suite is provided to ensure the functionality of the auditor. To run the tests, execute the following command:
```bash
python3 -m unittest tests.py
```

## License
This utility is provided under the MIT License. See the LICENSE file for more details.

## Contact
For questions or support, please contact the maintainer:
- Email: support@example.com
- GitHub: https://github.com/example/apfs-snapshot-auditor
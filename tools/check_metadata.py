"""Check project metadata syntax without building or loading the application."""

import json
from pathlib import Path
import sys
import xml.etree.ElementTree as ET


XML_INPUTS = (
    ("CGALib/*.vcxproj", "Project"),
    ("CGALib/*.vcxproj.filters", "Project"),
    ("cgahook/*.vcxproj", "Project"),
    ("cgahook/*.vcxproj.filters", "Project"),
    ("CGAssistant/*.ui", "ui"),
    ("CGAssistant/resource.qrc", "RCC"),
    ("CGAssistant/lang.ts", "TS"),
)


def check(root):
    checked = 0
    failures = 0
    package = root / "CGANode/package.json"
    try:
        value = json.loads(package.read_text(encoding="utf-8"))
        if not isinstance(value, dict):
            raise ValueError("package.json must contain an object")
        checked += 1
    except (OSError, UnicodeError, ValueError) as error:
        print("FAIL CGANode/package.json: {}".format(error), file=sys.stderr)
        failures += 1

    for pattern, expected_root in XML_INPUTS:
        paths = sorted(root.glob(pattern))
        if not paths:
            print("FAIL missing metadata: {}".format(pattern), file=sys.stderr)
            failures += 1
        for path in paths:
            try:
                tag = ET.parse(path).getroot().tag.rsplit("}", 1)[-1]
                if tag != expected_root:
                    raise ValueError("expected XML root {}".format(expected_root))
                checked += 1
            except (OSError, UnicodeError, ET.ParseError, ValueError) as error:
                print("FAIL {}: {}".format(path.relative_to(root), error),
                      file=sys.stderr)
                failures += 1

    print("Metadata: {} valid files, {} failures".format(checked, failures))
    print("Syntax/root checks only; Windows build and runtime tests are separate.")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(check(Path(__file__).resolve().parents[1]))

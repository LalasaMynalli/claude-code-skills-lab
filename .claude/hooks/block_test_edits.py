import json
import re
import sys


def last_user_text(transcript_path: str) -> str:
    try:
        with open(transcript_path, "r", encoding="utf-8") as f:
            lines = f.readlines()
    except OSError:
        return ""
    for line in reversed(lines):
        try:
            entry = json.loads(line)
        except json.JSONDecodeError:
            continue
        if entry.get("type") == "user":
            content = entry.get("message", {}).get("content", "")
            if isinstance(content, list):
                content = " ".join(
                    part.get("text", "") for part in content if isinstance(part, dict)
                )
            return content
    return ""


def main() -> int:
    payload = json.load(sys.stdin)
    tool_input = payload.get("tool_input", {})
    file_path = tool_input.get("file_path", "")

    if "tests/" not in file_path.replace("\\", "/"):
        return 0

    transcript_path = payload.get("transcript_path", "")
    user_text = last_user_text(transcript_path)

    if re.search(r"allow tappa edit", user_text, re.IGNORECASE):
        return 0

    sys.stderr.write(
        f"Blocked: edit to '{file_path}' under tests/ requires the phrase "
        "'allow tappa edit' in the same request.\n"
    )
    return 2


if __name__ == "__main__":
    sys.exit(main())

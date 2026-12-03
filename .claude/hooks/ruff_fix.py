"""PostToolUse hook: Claude가 고친 .py 파일에 `ruff check --fix`를 적용한다."""

import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]


def main() -> int:
    try:
        payload = json.loads(sys.stdin.buffer.read().decode("utf-8"))
        path = pathlib.Path(payload["tool_input"]["file_path"]).resolve()
    except (ValueError, KeyError, TypeError):
        return 0
    if path.suffix != ".py" or not path.is_relative_to(ROOT) or not path.is_file():
        return 0

    candidates = (ROOT / ".venv/Scripts/ruff.exe", ROOT / ".venv/bin/ruff")
    ruff = next((p for p in candidates if p.is_file()), None)
    if ruff is None:
        return 0

    # F401(미사용 import)은 지우지 않는다: 작업 중에 먼저 넣은 import가 사라지지 않게 한다.
    result = subprocess.run(
        [str(ruff), "check", "--fix", "--unfixable", "F401", "--force-exclude", str(path)],
        cwd=ROOT,
        capture_output=True,
        encoding="utf-8",
        errors="replace",
    )
    if result.returncode == 0:
        return 0
    # 종료 코드 2면 stderr 내용이 Claude에게 전달된다.
    sys.stderr.reconfigure(encoding="utf-8")
    print(result.stdout + result.stderr, file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())

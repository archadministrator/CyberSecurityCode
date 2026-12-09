
import ctypes
import json
import subprocess
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
CONFIG_FILE = BASE_DIR / "config.json"
HOSTS_FILE = Path(r"C:\Windows\System32\drivers\etc\hosts")
MARK_START = "# >>> WEB_BLOCKER START >>>"
MARK_END = "# <<< WEB_BLOCKER END <<<"
TASK_NAME = "WebBlocker_Unblock"


def is_admin() -> bool:
    try:
        return bool(ctypes.windll.shell32.IsUserAnAdmin())
    except Exception:
        return False


def load_config() -> dict:
    with open(CONFIG_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def read_hosts() -> str:
    return HOSTS_FILE.read_text(encoding="utf-8", errors="surrogateescape")


def strip_block(text: str) -> tuple[str, bool]:
    """Loại bỏ phần do block_sites.py thêm vào. Trả về (nội dung mới, có thay đổi không)."""
    lines, skipping, found = [], False, False
    for line in text.splitlines():
        if line.strip() == MARK_START:
            skipping = found = True
            continue
        if line.strip() == MARK_END:
            skipping = False
            continue
        if not skipping:
            lines.append(line)
    return "\n".join(lines).rstrip() + "\n", found


def flush_dns() -> None:
    subprocess.run(["ipconfig", "/flushdns"], capture_output=True)


def unblock() -> None:
    content, found = strip_block(read_hosts())
    if not found:
        print("Không tìm thấy domain nào đang bị chặn bởi script này.")
        return
    HOSTS_FILE.write_text(content, encoding="utf-8", errors="surrogateescape")
    flush_dns()
    print("Đã mở chặn tất cả các trang web.")


def schedule() -> None:
    cfg = load_config()
    run_time = cfg.get("schedule", {}).get("unblock_time", "18:00")
    command = f'"{sys.executable}" "{Path(__file__).resolve()}"'
    result = subprocess.run(
        ["schtasks", "/Create", "/TN", TASK_NAME, "/TR", command,
         "/SC", "DAILY", "/ST", run_time, "/RL", "HIGHEST", "/F"],
        capture_output=True, text=True,
    )
    print(result.stdout.strip() or result.stderr.strip())
    if result.returncode == 0:
        print(f"Đã tạo tác vụ '{TASK_NAME}' chạy mỗi ngày lúc {run_time}.")


def unschedule() -> None:
    result = subprocess.run(
        ["schtasks", "/Delete", "/TN", TASK_NAME, "/F"],
        capture_output=True, text=True,
    )
    print(result.stdout.strip() or result.stderr.strip())


def main() -> None:
    if sys.platform != "win32":
        sys.exit("Script này chỉ chạy trên Windows.")
    if not is_admin():
        sys.exit("Vui lòng chạy với quyền Administrator.")

    arg = sys.argv[1] if len(sys.argv) > 1 else ""
    if arg == "--schedule":
        schedule()
    elif arg == "--unschedule":
        unschedule()
    else:
        unblock()


if __name__ == "__main__":
    main()
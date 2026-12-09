
import ctypes
import json
import subprocess
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
CONFIG_FILE = BASE_DIR / "config.json"
HOSTS_FILE = Path(r"C:\Windows\System32\drivers\etc\hosts")
REDIRECT_IP = "127.0.0.1"
MARK_START = "# BLOCKING SOCIAL ON"
MARK_END = "# BLOCKING SOCIAL OFF"
TASK_NAME = "WebBlocker_Block"


def is_admin() -> bool:
    try:
        return bool(ctypes.windll.shell32.IsUserAnAdmin())
    except Exception:
        return False


def load_config() -> dict:
    with open(CONFIG_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def normalize(domain: str) -> str:
    d = domain.strip().lower()
    for prefix in ("https://", "http://"):
        if d.startswith(prefix):
            d = d[len(prefix):]
    return d.split("/")[0]


def read_hosts() -> str:
    return HOSTS_FILE.read_text(encoding="utf-8", errors="surrogateescape")


def strip_block(text: str) -> str:
    lines, skipping = [], False
    for line in text.splitlines():
        if line.strip() == MARK_START:
            skipping = True
            continue
        if line.strip() == MARK_END:
            skipping = False
            continue
        if not skipping:
            lines.append(line)
    return "\n".join(lines).rstrip() + "\n"


def flush_dns() -> None:
    subprocess.run(["ipconfig", "/flushdns"], capture_output=True)


def block() -> None:
    cfg = load_config()
    domains = sorted({normalize(d) for d in cfg.get("domains", []) if d.strip()})
    if not domains:
        print("config.json không có domain nào để chặn.")
        return
    entries = []
    for d in domains:
        entries.append(f"{REDIRECT_IP} {d}")
        if not d.startswith("www."):
            entries.append(f"{REDIRECT_IP} www.{d}")

    content = strip_block(read_hosts())
    content += "\n" + MARK_START + "\n" + "\n".join(entries) + "\n" + MARK_END + "\n"
    HOSTS_FILE.write_text(content, encoding="utf-8", errors="surrogateescape")
    flush_dns()
    print(f"Đã chặn {len(domains)} domain: {', '.join(domains)}")


def schedule() -> None:
    cfg = load_config()
    run_time = cfg.get("schedule", {}).get("block_time", "09:00")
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
    if not is_admin():
        sys.exit("Vui lòng chạy với quyền Administrator.")

    arg = sys.argv[1] if len(sys.argv) > 1 else ""
    if arg == "--schedule":
        schedule()
    elif arg == "--unschedule":
        unschedule()
    else:
        block() 

if __name__ == "__main__":
    main()
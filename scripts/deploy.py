"""C-Inspect AI: one-command deploy to GitHub Pages.

Run from anywhere inside the project:
    python3 scripts/deploy.py   (Windows: python scripts/deploy.py)

Steps: check tools -> GitHub login -> git name/email -> site URL in index.html -> commit ->
create repo + push -> enable GitHub Pages and wait for the site.
Safe to run again: finished steps are skipped, and new edits are published.
"""

import shutil
import subprocess
import sys
import time
import webbrowser
from pathlib import Path

REPO = "poultryguard-ai"  # keep: the printed QR code points to this URL
PLACEHOLDER = "__SITE_URL__"
ROOT = Path(__file__).resolve().parent.parent

# Make Vietnamese text print correctly in every Windows terminal.
for stream in (sys.stdout, sys.stderr):
    try:
        stream.reconfigure(encoding="utf-8", errors="replace", line_buffering=True)
    except Exception:
        pass


def step(title):
    print(f"\n=== {title} ===", flush=True)


def ok(msg):
    print(f"OK: {msg}", flush=True)


def stop(msg):
    print(f"\nDỪNG LẠI: {msg}", flush=True)
    sys.exit(1)


def run(args, capture=False, quiet=False):
    """Run a command in the project folder. Returns (exit_code, stdout_text)."""
    try:
        if capture or quiet:
            p = subprocess.run(args, cwd=ROOT, capture_output=True, text=True,
                               encoding="utf-8", errors="replace")
            return p.returncode, (p.stdout or "").strip()
        p = subprocess.run(args, cwd=ROOT)
        return p.returncode, ""
    except FileNotFoundError:
        return 127, ""


def main():
    if not (ROOT / "index.html").exists():
        stop(f"Không tìm thấy index.html trong {ROOT}")

    # 1. Tools
    step("1/7 Kiểm tra Git và GitHub CLI")
    missing = [pkg for exe, pkg in (("git", "Git.Git"), ("gh", "GitHub.cli")) if not shutil.which(exe)]
    if missing and sys.platform != "win32":
        stop("Thiếu git hoặc gh. Trên Ubuntu/WSL hãy cài theo hướng dẫn:\n"
             "  git: sudo apt install -y git\n"
             "  gh:  https://github.com/cli/cli/blob/trunk/docs/install_linux.md")
    if missing:
        if not shutil.which("winget"):
            stop(f"Thiếu {', '.join(missing)}. Hãy cài thủ công: https://git-scm.com và https://cli.github.com")
        print(f"Đang cài: {', '.join(missing)}")
        for pkg in missing:
            run(["winget", "install", "--id", pkg, "-e",
                 "--accept-source-agreements", "--accept-package-agreements"])
        stop("Đã cài xong công cụ. Hãy ĐÓNG HẲN VS Code, mở lại, rồi chạy lại: python scripts/deploy.py")
    ok("git và gh đều có.")

    # 2. GitHub login
    step("2/7 Đăng nhập GitHub")
    if run(["gh", "auth", "status"], quiet=True)[0] != 0:
        print("Copy mã 8 ký tự hiện ra, nhấn Enter, dán mã vào trình duyệt và bấm Authorize.", flush=True)
        run(["gh", "auth", "login", "--hostname", "github.com", "--git-protocol", "https", "--web"])
        if run(["gh", "auth", "status"], quiet=True)[0] != 0:
            stop("Đăng nhập GitHub chưa thành công. Chạy lại lệnh để thử lại.")
    run(["gh", "auth", "setup-git"], quiet=True)
    _, user = run(["gh", "api", "user", "--jq", ".login"], capture=True)
    if not user:
        stop("Không lấy được username GitHub. Chạy: gh auth login, rồi chạy lại lệnh.")
    site_url = f"https://{user}.github.io/{REPO}/"
    ok(f"đăng nhập với tài khoản {user}")
    print(f"Địa chỉ trang web: {site_url}")

    # 3. Git identity
    step("3/7 Tên và email cho Git")
    for key, prompt in (("user.name", "Nhập tên của bạn (ví dụ: Nguyen Van A): "),
                        ("user.email", "Nhập email của bạn (email dùng cho GitHub): ")):
        if not run(["git", "config", "--global", key], capture=True)[1]:
            value = ""
            while not value:
                value = input(prompt).strip()
            run(["git", "config", "--global", key, value])
    _, name = run(["git", "config", "--global", "user.name"], capture=True)
    _, mail = run(["git", "config", "--global", "user.email"], capture=True)
    ok(f"{name} <{mail}>")

    # 4. Site URL into index.html (Open Graph link preview). No extra libraries needed.
    step("4/7 Điền địa chỉ trang web vào index.html")
    index = ROOT / "index.html"
    html = index.read_text(encoding="utf-8")
    new_html = html.replace(PLACEHOLDER, site_url)
    if new_html != html:
        index.write_text(new_html, encoding="utf-8", newline="")
        ok(f"đã điền {site_url}")
    else:
        print("Đã điền từ trước, bỏ qua.")

    # 5. Commit
    step("5/7 Lưu thay đổi (git commit)")
    if not (ROOT / ".git").exists():
        run(["git", "init"])
    run(["git", "add", "-A"])
    if run(["git", "diff", "--cached", "--quiet"], quiet=True)[0] != 0:
        has_head = run(["git", "rev-parse", "--verify", "HEAD"], quiet=True)[0] == 0
        msg = "Update content" if has_head else "C-Inspect AI project page"
        if run(["git", "commit", "-m", msg])[0] != 0:
            stop("git commit thất bại (xem lỗi ở trên).")
    else:
        print("Không có thay đổi mới để commit.")
    run(["git", "branch", "-M", "main"])

    # 6. GitHub repo + push
    step("6/7 Đẩy code lên GitHub")
    if run(["gh", "repo", "view", f"{user}/{REPO}"], quiet=True)[0] != 0:
        code, _ = run(["gh", "repo", "create", REPO, "--public", "--source", ".",
                       "--remote", "origin", "--push"])
    else:
        if run(["git", "remote", "get-url", "origin"], quiet=True)[0] != 0:
            run(["git", "remote", "add", "origin", f"https://github.com/{user}/{REPO}.git"])
        code, _ = run(["git", "push", "-u", "origin", "main"])
    if code != 0:
        stop("Đẩy code lên GitHub thất bại. Chạy: gh auth login, rồi chạy lại lệnh.")
    ok(f"https://github.com/{user}/{REPO}")

    # 7. GitHub Pages
    step("7/7 Bật GitHub Pages và chờ trang lên (tối đa khoảng 5 phút)")
    pages_api = f"repos/{user}/{REPO}/pages"
    if run(["gh", "api", pages_api], quiet=True)[0] != 0:
        code, _ = run(["gh", "api", "-X", "POST", pages_api,
                       "-f", "source[branch]=main", "-f", "source[path]=/"], quiet=True)
        if code != 0:
            print("Không bật được Pages tự động. Làm bằng tay: repo > Settings > Pages > "
                  "Deploy from a branch > main / (root) > Save")
    status = ""
    for i in range(1, 31):
        _, status = run(["gh", "api", pages_api, "--jq", ".status"], capture=True)
        print(f"  Trạng thái: {status or '...'} ({i * 10} giây)", flush=True)
        if status == "built":
            break
        time.sleep(10)

    print()
    if status == "built":
        print(f"XONG! Trang web: {site_url}")
        webbrowser.open(site_url)
    else:
        print(f"Trang vẫn đang build. Đợi thêm 1-2 phút rồi mở: {site_url}")
    print(f"Dùng địa chỉ này để tạo mã QR cho poster: {site_url}")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nĐã dừng.")
        sys.exit(1)

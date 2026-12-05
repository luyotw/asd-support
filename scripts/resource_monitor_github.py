"""Load the monitoring baseline and publish review tickets on GitHub Actions."""
import argparse
import base64
import hashlib
import json
import os
import subprocess
import tempfile
from pathlib import Path

BRANCH = "resource-monitor-state"
STATE_FILE = "resource-monitor-state.json"
LABEL = "resource-update"


def api(path, payload=None, method=None, paginate=False):
    command = ["gh", "api", path]
    if method:
        command += ["--method", method]
    if paginate:
        command += ["--paginate", "--slurp"]
    if payload is None:
        output = subprocess.check_output(command, text=True)
    else:
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / "payload.json"
            path.write_text(json.dumps(payload, ensure_ascii=False))
            output = subprocess.check_output([*command, "--input", str(path)], text=True)
    return json.loads(output) if output.strip() else None


def fetch_state(repo, work):
    ref = f"refs/heads/{BRANCH}"
    refs = api(f"{repo}/git/matching-refs/heads/{BRANCH}")
    exists = any(item["ref"] == ref for item in refs)
    sha = None
    if exists:
        files = api(f"{repo}/contents?ref={BRANCH}")
        sha = next((file["sha"] for file in files if file["path"] == STATE_FILE), None)
        if sha:
            blob = api(f"{repo}/git/blobs/{sha}")
            saved = json.loads(base64.b64decode(blob["content"]))
            if "pending" in saved:
                # A prior run saved this report before posting. Finish it before scanning again.
                sha = deliver_pending(repo, saved, sha)
            (work / "previous.json").write_text(serialize(saved))
    (work / "git-state.json").write_text(json.dumps({"exists": exists, "sha": sha}))


def serialize(state):
    return json.dumps(state, ensure_ascii=False, sort_keys=True)


def save_state(repo, state, sha):
    payload = {"message": "Update resource monitoring baseline", "branch": BRANCH,
               "content": base64.b64encode(serialize(state).encode()).decode()}
    if sha:
        payload["sha"] = sha
    saved = api(f"{repo}/contents/{STATE_FILE}", payload, "PUT")
    return saved["content"]["sha"]


def issue_bodies(findings, revision, run_url):
    # Keep a safety margin below the GitHub body limit, without dropping findings.
    batches = []
    current = []
    size = 0
    for lines in findings:
        for line in lines:
            length = len(line.encode()) + 2
            if size + length > 38_000:
                batches.append(current)
                current, size = [], 0
            current.append(line)
            size += length
        current.append("")
    if current:
        batches.append(current)
    for index, lines in enumerate(batches, 1):
        batch = "\n".join(lines)
        fingerprint = hashlib.sha256(f"{revision}\n{batch}".encode()).hexdigest()
        marker = f"<!-- starharbor-resource-monitor:{fingerprint} -->"
        body = f"""{marker}
這是星泊例行監測偵測到的變動，請核對原始公告，再決定是否需要修改文章。

{batch}
[本次 GitHub Actions 紀錄]({run_url})
"""
        yield index, len(batches), marker, body


def deliver_pending(repo, saved, sha):
    pending = saved["pending"]
    labels = api(f"{repo}/labels?per_page=100", paginate=True)
    if not any(label["name"] == LABEL for page in labels for label in page):
        api(f"{repo}/labels", {"name": LABEL, "color": "2F6F58", "description": "星泊資源來源監測"}, "POST")
    issues = api(f"{repo}/issues?state=all&labels={LABEL}&per_page=100", paginate=True)
    existing = [issue.get("body") or "" for page in issues for issue in page]
    for index, total, marker, body in issue_bodies(pending["findings"], sha, pending["run_url"]):
        if any(marker in other for other in existing):
            continue
        title = f"資源來源更新待確認｜{pending['date']}"
        if total > 1:
            title += f"（{index}/{total}）"
        issue = api(f"{repo}/issues", {"title": title, "body": body, "labels": [LABEL]}, "POST")
        print(f"已建立待複查 Issue {issue['html_url']}")
    del saved["pending"]
    return save_state(repo, saved, sha)


def publish(repo, work, today):
    report = json.loads((work / "report.json").read_text())
    state = json.loads((work / "git-state.json").read_text())
    lines = [f"直接檢查 {report['checked']} 個來源，成功 {report['success']} 個。",
             f"歐噴公告索引：{report['openfun']}",
             f"官方來源本次偵測到 {report['official_changes']} 個網址有相關變動。"]
    if report["openfun_ok"]:
        lines += [
            f"已成功直查的公告頁中，{report['openfun_with_details']} 頁在歐噴亦有同網址的本文及日期線索。",
            f"歐噴本次偵測到 {report['openfun_changes']} 個網址有相關變動，"
            f"其中 {report['shared_changes']} 個網址兩邊都偵測到。",
        ]
    lines.append(f"待複查項目：{len(report['findings'])}。")
    if report.get("indexes"):
        lines += ["", "各公告入口本次讀取結果", ""]
        lines.extend(f"- {name}：{result}" for name, result in report["indexes"].items())
    if report["failed"]:
        lines += ["", "這次無法讀取的來源", "", *(f"- {item}" for item in report["failed"])]
    with Path(os.environ["GITHUB_STEP_SUMMARY"]).open("a") as summary:
        summary.write("\n".join(lines) + "\n")
    if report["success"] == 0 and not report["openfun_ok"]:
        raise RuntimeError("歐噴與直接來源均無成功結果，保留上次監測基準")

    if not state["exists"]:
        api(f"{repo}/git/refs", {"ref": f"refs/heads/{BRANCH}", "sha": os.environ["GITHUB_SHA"]}, "POST")
    saved = json.loads((work / "state.json").read_text())
    if report["findings"]:
        run_url = f"{os.environ['GITHUB_SERVER_URL']}/{os.environ['GITHUB_REPOSITORY']}/actions/runs/{os.environ['GITHUB_RUN_ID']}"
        saved["pending"] = {"date": today, "findings": report["findings"], "run_url": run_url}
        # Persist the exact report before opening issues so retries can replay it unchanged.
        pending_sha = save_state(repo, saved, state["sha"])
        deliver_pending(repo, saved, pending_sha)
    elif not (work / "previous.json").exists() or (work / "previous.json").read_text() != serialize(saved):
        save_state(repo, saved, state["sha"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=("load", "publish"))
    parser.add_argument("work", type=Path)
    args = parser.parse_args()
    repo = f"repos/{os.environ['GITHUB_REPOSITORY']}"
    args.work.mkdir(parents=True, exist_ok=True)
    if args.operation == "load":
        fetch_state(repo, args.work)
    else:
        publish(repo, args.work, os.environ["MONITOR_DATE"])


if __name__ == "__main__":
    main()

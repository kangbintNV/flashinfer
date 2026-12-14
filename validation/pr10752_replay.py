"""Historical I/O adapter; checker source remains pinned and unmodified."""

import base64
import copy
import hashlib
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import time
import urllib.request
from dataclasses import asdict

ROOT = Path.cwd()
CODE = ROOT / "checker"
OUT = ROOT / "reports"
OUT.mkdir(exist_ok=True)
DEST = os.environ["GITHUB_REPOSITORY"]
PIN = "ecceb7ea433bc35f8b78d5e81ae681ace5780e6c"
sys.path[:0] = [str(CODE / "scripts/infra"), str(CODE / "scripts/infra/pr_checks")]
import check_bot_run_request as bot
from pr_checks.api_gate import Context, Gate
from pr_checks.github_api import GitHub
from merged_source import MergedSource


def save(name, data):
    text = json.dumps(data, indent=2, ensure_ascii=False)
    for value in (os.getenv("GH_TOKEN"), os.getenv("INFERENCE_API_KEY")):
        if value:
            text = text.replace(value, "[redacted]")
    (OUT / name).write_text(text)


def gh(path):
    raw = subprocess.check_output(["gh", "api", path], text=True, timeout=90)
    return json.loads(raw) if raw.strip() else None


def git(*args):
    return subprocess.check_output(
        ["git", "-C", str(CODE), *args], text=True, stderr=subprocess.PIPE
    ).strip()


def pages(path):
    rows = []
    for page in range(1, 101):
        batch = gh(path + ("&" if "?" in path else "?") + f"per_page=100&page={page}")
        rows.extend(batch)
        if len(batch) < 100:
            return rows
    raise RuntimeError("Historical evidence pagination incomplete")


def resolve():
    event = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text())
    requested = os.getenv("REQUESTED_PR", "").strip()
    if requested:
        return gh(f"repos/{DEST}/pulls/{int(requested)}")
    run = event["workflow_run"]
    head = run["head_sha"]
    linked = run.get("pull_requests") or []
    candidates = [gh(f"repos/{DEST}/pulls/{x['number']}") for x in linked]
    if not candidates:
        candidates = pages(f"repos/{DEST}/pulls?state=open")
    matches = [
        p
        for p in candidates
        if p["head"]["sha"] == head
        and p["base"]["ref"].startswith("codex/validate10752-20261214-")
    ]
    if len(matches) != 1:
        raise RuntimeError(f"Expected one historical PR for {head}, got {len(matches)}")
    return matches[0]


def source_spec(pr):
    if not pr["base"]["ref"].startswith("codex/validate10752-20261214-"):
        raise RuntimeError("Not an authorized experiment PR")
    blob = gh(
        f"repos/{DEST}/contents/experiments/pr10752-source.json?ref={pr['head']['sha']}"
    )
    spec = json.loads(base64.b64decode(blob["content"]))
    assert spec["checker_sha"] == PIN
    for side in ("source_base", "source_head", "snapshot_sha"):
        assert len(spec[side]) == 40 and all(
            c in "0123456789abcdef" for c in spec[side]
        )
    return spec


class APIAdapter(GitHub):
    """Map only historical base branch identity; decisions/publication use Gate."""

    def __init__(self, actual):
        super().__init__(os.environ["GH_TOKEN"])
        self.actual = actual

    def request(self, method, path, data=None):
        if path == f"repos/{DEST}/git/ref/heads/main":
            path = f"repos/{DEST}/git/ref/heads/{self.actual['base']['ref']}"
        result = super().request(method, path, data)
        if method == "GET" and path == f"repos/{DEST}/pulls/{self.actual['number']}":
            result["base"]["ref"] = "main"
        return result


class HistoricalBot(bot.Client):
    """Frozen original source/comments in; current experiment-head status out."""

    def __init__(self, actual, spec, source_pr, changed, comments):
        super().__init__(DEST, timeout=540)
        self.actual, self.spec, self.changed, self.frozen_comments = (
            actual,
            spec,
            changed,
            comments,
        )
        self.virtual = copy.deepcopy(source_pr)
        self.virtual.update(
            number=actual["number"], state="open", changed_files=len(changed)
        )
        self.virtual["head"]["sha"] = spec["source_head"]
        self.virtual["base"].update(ref="main", sha=spec["source_base"])
        self.virtual["base"]["repo"]["full_name"] = DEST
        self.out = bot.Client(DEST, timeout=660)
        self.published = []

    def get_pr_details(self, number):
        assert number == self.actual["number"]
        return copy.deepcopy(self.virtual)

    def get_current_base_sha(self, pr):
        return self.spec["source_base"]

    def get_pr_files_at(self, pr, base_sha):
        assert base_sha == self.spec["source_base"]
        self._comparison = (base_sha, self.spec["source_head"], base_sha)
        return copy.deepcopy(self.changed)

    def get_pr_files(self, number):
        return copy.deepcopy(self.changed)

    def comments(self, number):
        return copy.deepcopy(self.frozen_comments)

    def shared_head(self, pr):
        return self.out.shared_head(self.actual)

    def has_bot_response_success(self, pr):
        return self.out.has_bot_response_success(self.actual)

    def set_status(self, pr, state, description, target_url=None, **kwargs):
        live = self.out.get_pr_details(self.actual["number"])
        assert (
            live["head"]["sha"] == self.actual["head"]["sha"]
            and live["base"]["sha"] == self.actual["base"]["sha"]
        )
        self.published.append(
            {"state": state, "description": description, "context": bot.STATUS_CONTEXT}
        )
        return self.out.set_status(self.actual, state, description, target_url)

    def get_pr_merge_commit(self, repository, number, base_sha, head_sha):
        commit = self.out.request(
            f"repos/{DEST}/git/commits/{self.spec['snapshot_sha']}"
        )
        assert [p["sha"] for p in commit["parents"]] == [base_sha, head_sha]
        return commit

    def get_repository_tree(self, repository, sha):
        return self.out.request(f"repos/{DEST}/git/trees/{sha}?recursive=1")

    def get_repository_blob(self, repository, sha, max_bytes):
        record = self.out.request(f"repos/{DEST}/git/blobs/{sha}")
        data = base64.b64decode(record["content"])
        if len(data) > max_bytes:
            raise bot.TargetSelectionError("Historical source exceeds limit")
        assert hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest() == sha
        return data.decode("utf-8")

    def get_metadata_patches(self, base_sha, head_sha):
        obj = MergedSource.__new__(MergedSource)
        obj.root, obj.env, obj.deadline = CODE, dict(os.environ), self.deadline
        return obj.metadata_patches(base_sha, head_sha)

    def close_merge_snapshot(self):
        pass


def main():
    actual = resolve()
    spec = source_spec(actual)
    save(
        "experiment.json",
        {
            "pr": actual["number"],
            "head": actual["head"]["sha"],
            "base": actual["base"]["sha"],
            "spec": spec,
            "checker": git("rev-parse", "HEAD"),
        },
    )
    assert git("rev-parse", "HEAD") == PIN
    for path, expected in spec["checker_hashes"].items():
        assert hashlib.sha256((CODE / path).read_bytes()).hexdigest() == expected, path
    # Fetch immutable source objects only; never checkout or execute them.
    git(
        "fetch",
        "--no-tags",
        "--filter=blob:none",
        "--depth=6",
        "origin",
        actual["head"]["sha"],
    )
    if spec["lane"] == "bot" and spec["source_number"] == 10588:
        model = bot.InferenceHub()
        model.deadline = time.monotonic() + 65
        try:
            answer = model.complete({}, 'Return exactly {"ok":true} as JSON.')
            save("service-probe.json", {"ok": answer.get("ok") is True})
        except Exception as error:
            save(
                "service-probe.json",
                {
                    "ok": False,
                    "status_code": getattr(error, "status_code", None),
                    "error": str(error)[:500],
                },
            )
    os.chdir(CODE)
    result = {
        "lane": spec["lane"],
        "source_pr": spec["source_number"],
        "experiment_pr": actual["number"],
        "experiment_head": actual["head"]["sha"],
        "checker_sha": PIN,
        "source_base": spec["source_base"],
        "source_head": spec["source_head"],
        "adaptation": "Historical I/O replay; custom experiment base branch mapped to main. No branch-protection claim.",
    }
    if spec["lane"] == "api":
        api = APIAdapter(actual)
        gate = Gate(api, Context(DEST, os.environ["GITHUB_RUN_ID"], {}))
        gate.run_scan(actual["number"], expected_head=actual["head"]["sha"])
        report_path = CODE / "reports/public-api.json"
        report = json.loads(report_path.read_text())
        save("api-report.json", report)
        result.update(
            report=report,
            statuses=[
                s
                for s in gate.statuses(actual)
                if s["context"] in ("API compatibility", gate.scan_context(actual))
            ][:6],
        )
    else:
        source_number = spec["source_number"]
        source_pr = gh(f"repos/flashinfer-ai/flashinfer/pulls/{source_number}")
        comparison = gh(
            f"repos/flashinfer-ai/flashinfer/compare/{spec['source_base']}...{spec['source_head']}?per_page=1"
        )
        changed = comparison["files"]
        expected = git(
            "diff", "--name-only", spec["source_base"], spec["source_head"]
        ).splitlines()
        assert len(changed) == len(expected) and {
            x["filename"] for x in changed
        } == set(expected)
        comments = pages(
            f"repos/flashinfer-ai/flashinfer/issues/{source_number}/comments"
        )
        save("source-comments.json", comments)
        save("source-files.json", changed)
        result["comment_sha256"] = hashlib.sha256(
            json.dumps(comments, sort_keys=True).encode()
        ).hexdigest()
        calls = []
        original_open = urllib.request.urlopen

        def recorded(req, *args, **kwargs):
            if not getattr(req, "full_url", "").endswith("/chat/completions"):
                return original_open(req, *args, **kwargs)
            payload = json.loads(req.data)
            index = len(calls) + 1
            row = {"index": index, "effort": payload.get("reasoning_effort", "default")}
            calls.append(row)
            save(f"model-{index}-request.json", payload)
            try:
                with original_open(req, *args, **kwargs) as response:
                    raw = response.read(100001)
                save(f"model-{index}-response.json", json.loads(raw))
                row["http_status"] = 200
                return io.BytesIO(raw)
            except Exception as error:
                row["http_status"] = getattr(error, "code", None)
                row["error_type"] = type(error).__name__
                raise

        urllib.request.urlopen = recorded
        client = HistoricalBot(actual, spec, source_pr, changed, comments)
        verdict = bot.run_pr(client, actual["number"])
        result.update(
            formal=asdict(verdict), publication=client.published, model_calls=calls
        )
        if verdict.reason == "bot_response_found":
            bot.STATUS_CONTEXT = "GPU Impact Diagnostic (no original replies)"
            diagnostic = HistoricalBot(actual, spec, source_pr, changed, [])
            result["diagnostic"] = asdict(bot.run_pr(diagnostic, actual["number"]))
        save("bot-result.json", result)
    save("result.json", result)
    print(
        json.dumps(
            {
                "source_pr": spec["source_number"],
                "experiment_pr": actual["number"],
                "lane": spec["lane"],
                "checker_sha": PIN,
            }
        )
    )


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        save(
            "infrastructure-error.json",
            {"type": type(error).__name__, "error": str(error)[:1500]},
        )
        raise

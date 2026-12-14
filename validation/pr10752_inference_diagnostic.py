"""Compare minimal Inference Hub requests without logging credentials."""

import concurrent.futures
import json
import os
import urllib.error
import urllib.request
from pathlib import Path


def check(model, agent):
    key = os.environ["INFERENCE_API_KEY"]
    payload = {
        "model": model,
        "messages": [
            {"role": "user", "content": "Reply with exactly: HUB_OK 17+25=42"}
        ],
        "max_tokens": 512,
    }
    headers = {"Authorization": "Bearer " + key, "Content-Type": "application/json"}
    if agent:
        headers["User-Agent"] = agent
    req = urllib.request.Request(
        "https://inference-api.nvidia.com/v1/chat/completions",
        data=json.dumps(payload).encode(),
        headers=headers,
    )
    row = {"model": model, "user_agent": agent or "Python default"}
    try:
        with urllib.request.urlopen(req, timeout=50) as response:
            data = json.loads(response.read(100000))
            row.update(
                status=response.status,
                returned_model=data.get("model"),
                content=data.get("choices", [{}])[0].get("message", {}).get("content"),
            )
    except urllib.error.HTTPError as error:
        body = error.read(1000).decode("utf-8", "replace").replace(key, "[redacted]")
        row.update(
            status=error.code,
            error=body,
            headers={
                k: v
                for k, v in error.headers.items()
                if k.lower()
                in {"server", "content-type", "via", "x-cache", "x-amzn-waf-action"}
            },
        )
    except Exception as error:
        row.update(error=type(error).__name__)
    return row


def main():
    key = os.environ["INFERENCE_API_KEY"]
    shape = {
        "present": bool(key),
        "outer_whitespace": key != key.strip(),
        "contains_line_break": "\n" in key or "\r" in key,
        "includes_bearer_prefix": key.lower().startswith("bearer "),
        "outer_quotes": key.startswith(('"', "'")) or key.endswith(('"', "'")),
    }
    combinations = [
        (model, agent)
        for model in ("openai/openai/gpt-6-luna", "azure/openai/gpt-6-luna")
        for agent in (None, "FlashInfer-CI-Bot")
    ]
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        results = list(pool.map(lambda pair: check(*pair), combinations))
    evidence = {"credential_shape": shape, "results": results}
    text = json.dumps(evidence, indent=2)
    Path("inference-diagnostic.json").write_text(text + "\n")
    print(text)


if __name__ == "__main__":
    main()

import hashlib
import hmac
import json
import os
from datetime import datetime, timezone

import requests


def main():
    now = datetime.now(timezone.utc)
    ms = now.microsecond // 1000
    timestamp = now.strftime(f"%Y-%m-%dT%H:%M:%S.{ms:03d}Z")

    run_id = os.environ["GITHUB_RUN_ID"]
    repository = os.environ["GITHUB_REPOSITORY"]
    action_run_link = f"https://github.com/{repository}/actions/runs/{run_id}"

    payload = {
        "action_run_link": action_run_link,
        "email": "jareddlewis@gmail.com",
        "name": "Jared Lewis",
        "repository_link": "https://github.com/jaredDlewis/b12-application",
        "resume_link": "https://www.linkedin.com/in/jareddlewis/",
        "timestamp": timestamp,
    }

    body = json.dumps(payload, separators=(",", ":"), sort_keys=True).encode("utf-8")

    signing_secret = os.environ["SIGNING_SECRET"].encode("utf-8")
    hex_digest = hmac.new(signing_secret, body, hashlib.sha256).hexdigest()

    headers = {
        "Content-Type": "application/json",
        "X-Signature-256": f"sha256={hex_digest}",
    }

    response = requests.post("https://b12.io/apply/submission", data=body, headers=headers)
    response.raise_for_status()

    result = response.json()
    print(f"Submission receipt: {result['receipt']}")


if __name__ == "__main__":
    main()

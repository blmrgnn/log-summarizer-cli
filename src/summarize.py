"""Log summarizer CLI: skeleton. Fill the TODOs yourself (use Copilot to ask, not to write it all)."""
import json
import sys
from pathlib import Path

MAX_CHARS = 8000  # crude limit so huge logs don't blow the context window


def read_log(path: str) -> str:
    text = Path(path).read_text(errors="ignore")
    # keep the end of the log: failures usually appear last
    return text[-MAX_CHARS:]


def call_llm(log_text: str) -> str:
    # TODO Day 11: call your chosen LLM API here, key from environment variable
    # TODO Day 12: ask for JSON {failure_category, likely_cause, severity}
    raise NotImplementedError


def parse_summary(raw: str) -> dict:
    # TODO: json.loads, check required keys, raise a clear error if invalid
    data = json.loads(raw)
    return data


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: python src/summarize.py <logfile>")
        sys.exit(1)
    log_text = read_log(sys.argv[1])
    summary = parse_summary(call_llm(log_text))
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()

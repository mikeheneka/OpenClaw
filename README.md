# OpenClaw Test Application

This repository hosts a tiny Python command-line application that exercises a handful of "sanity" checks:

1. Perform an HTTP GET request (default: `https://httpbin.org/get`).
2. Measure latency + HTTP status and surface a compact report.
3. Optionally show a short excerpt of the response payload for quick validation.

It's intentionally lightweight so you can quickly verify that outbound networking, Python, and the surrounding toolchain are functioning on a target machine.

## Requirements

- Python 3.9+
- `pip` (for installing dependencies)

## Getting Started

```bash
# create+activate a virtual environment (optional but recommended)
python3 -m venv .venv
source .venv/bin/activate  # or .venv\\Scripts\\activate on Windows

pip install -r requirements.txt
```

## Usage

```bash
python -m openclaw_tester
```

Sample output:

```
$ python -m openclaw_tester
✅ GET https://httpbin.org/get returned 200 in 184.21 ms
   Content-Type: application/json
   Body preview: {
     "args": {},
     "headers": {
       "Accept": "*/*",
       "Accept-Encoding": "gzip, deflate"
```

### CLI options

```
python -m openclaw_tester --url https://example.org --timeout 10 --show-body
```

| Option | Description |
| ------ | ----------- |
| `--url` | Override the test URL (defaults to `https://httpbin.org/get`). |
| `--timeout` | Set the HTTP timeout in seconds (default: 5). |
| `--show-body` | Print a longer excerpt (first 500 chars) of the response body. |

## Why this exists

This repo gives us a place to experiment with GitHub automation while keeping the code simple, dependency-light, and free of personal data.

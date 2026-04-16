# Security Module Documentation

## 1) System Overview

### Problem
This mini-assignment demonstrates a basic security layer for an AI agent-style text workflow.  
Without safeguards, user input can cause issues such as abusive requests, malformed input handling errors, prompt injection attempts, or excessive request spam.

### Workflow
The main entry point is `run_secure_workflow(user_input: str, user_id: str = "default")` in `security.py`.  
It processes each request in this order:

1. Rate limit check  
2. Input validation  
3. Input sanitization  
4. Ethical input check  
5. Mock model output generation  
6. Ethical output check  
7. Structured response return

### Key Components
- `InputValidator`
  - Checks type, emptiness, max length, and basic malformed patterns.
  - Sanitizes input by escaping `<` and `>` and normalizing whitespace.
- `RateLimiter`
  - Tracks timestamps per `user_id`.
  - Enforces a fixed request limit within a time window.
- `EthicalGuard`
  - Blocks harmful or unsafe request patterns.
  - Blocks prompt-injection-like phrases (e.g., attempts to override instructions).
  - Performs a basic safety check on model output.
- `run_secure_workflow(...)`
  - Orchestrates all controls and returns user-friendly structured dictionaries.
- Logging
  - Security-relevant events and outcomes are logged to `security.log`.

---

## 2) Threat Model

### Assets to Protect
- Service availability (prevent abuse/spam)
- Basic integrity of system behavior (resist instruction bypass attempts)
- Safe output behavior (avoid clearly harmful content)
- Predictable handling of unexpected input format

### Likely Threats
- **Input abuse:** empty, malformed, or oversized payloads
- **Prompt injection:** attempts such as “ignore previous instructions”
- **Harmful content requests:** violent/illegal request intents
- **Denial of service (basic):** repeated rapid requests by same user

### Assumptions
- The module runs in a trusted local Python environment.
- `user_id` is provided by the caller and is not cryptographically verified.
- This is an educational baseline, not a production-grade security framework.

---

## 3) Security Measures Implemented

### A) Input Validation
Implemented in `InputValidator.validate(...)`:
- Rejects non-string input
- Rejects empty/whitespace-only input
- Rejects inputs above configured max length (default: 500 chars)
- Rejects basic malformed patterns (e.g., suspicious control chars)

### B) Sanitization
Implemented in `InputValidator.sanitize(...)`:
- Escapes angle brackets (`<` and `>`) via HTML escaping
- Normalizes multiple whitespace characters into single spaces
- Trims leading/trailing spaces

This reduces simple script-like payload effects in downstream display/use.

### C) Rate Limiting
Implemented in `RateLimiter.allow_request(...)`:
- Per-user request tracking via in-memory timestamps
- Fixed threshold model (default: 5 requests per 60 seconds)
- Blocks additional requests with friendly retry message

### D) Ethical Guardrails
Implemented in `EthicalGuard`:
- Input filtering for harmful intents and prompt-injection phrases
- Output filtering for blocked harmful terms
- Returns safe rejection messages when blocked

### E) Logging and Auditability
Via Python `logging` in `security.py`:
- Logs workflow successes and blocked events
- Includes reason and user context (`user_id`) for debugging/audit
- Writes to `security.log`

---

## 4) How to Use the Security Module

## Quick Start
1. Put `security.py` in your project.
2. Import and call `run_secure_workflow(...)`.
3. Handle returned dict fields (`status`, `ok`, `message`, `data`).

Example:

```python
from security import run_secure_workflow

result = run_secure_workflow("Hello, summarize this text.", user_id="u123")

if result["ok"]:
    print(result["data"]["output"])
else:
    print(result["message"])
```

### Run Demo
Use the included demo script:

```bash
python demo.py
```

The demo prints 8 scenarios:
1. Safe input  
2. Too long input  
3. Empty input  
4. HTML/script-like input (sanitization)  
5. Harmful request blocked  
6. Prompt injection blocked  
7. Rate limiting triggered  
8. Optional human review flag case

### Run Tests
Use Python’s built-in unittest runner:

```bash
python -m unittest -v test_security.py
```

---

## 5) Limitations

This implementation is intentionally simple and educational. Key limitations:

- **In-memory state only:** rate-limit data resets on process restart.
- **Single-process scope:** no shared limiter state across multiple servers/processes.
- **Pattern-based checks:** ethical checks rely on simple regex patterns and can be bypassed.
- **No advanced context awareness:** does not deeply reason about nuanced harmful intent.
- **Basic sanitization only:** escapes `<`/`>` and normalizes whitespace, but is not a full sanitizer for all contexts.
- **No auth/identity guarantees:** `user_id` trust and identity verification are outside module scope.
- **Limited logging hardening:** no rotation, retention policy, redaction strategy, or secure transport.

For production usage, this should be extended with stronger moderation models, centralized rate limiting (e.g., Redis), robust authentication, structured audit logging, and deeper policy enforcement.

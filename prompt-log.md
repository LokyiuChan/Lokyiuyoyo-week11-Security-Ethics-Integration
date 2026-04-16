# Python mini-assignment for AI agent system
_Exported on 2026/4/16 at 22:19:07 [GMT+8] from Cursor (3.1.10)_

---

**User**

You are helping me complete a Python mini-assignment for an AI agent system.

I need these files:
1. security.py
2. demo.py
3. test_security.py

Write only security.py first,
Need these classes:
- InputValidator
- RateLimiter
- EthicalGuard

Also include:
- logging to security.log
- run_secure_workflow(user_input: str, user_id: str = "default") -> dict

Requirements:
- InputValidator validates type, empty input, max length, basic malformed input
- sanitize escapes < and > and normalizes whitespace
- RateLimiter tracks requests per user_id using timestamps
- EthicalGuard blocks harmful content and prompt injection phrases
- workflow order:
  1. rate limit
  2. input validation
  3. sanitization
  4. ethical input check
  5. mock model output
  6. ethical output check
  7. structured dict response

Keep it simple, readable, and use standard library only.
Add type hints and docstrings.
Return user-friendly messages.


---

**Cursor**

Understood — I’ll create `security.py` now with the three classes and `run_secure_workflow(...)` in the exact step order you specified, including logging, type hints, and user-friendly responses. I’ll keep it standard-library only and readable.

I confirmed the folder is ready; next I’m adding `security.py` with the full workflow and guardrails.

Implemented `security.py` with everything requested:

- Added classes: `InputValidator`, `RateLimiter`, `EthicalGuard`
- Added logging to `security.log`
- Added `run_secure_workflow(user_input: str, user_id: str = "default") -> dict`
- Enforced exact workflow order:
  1. rate limit
  2. input validation
  3. sanitization
  4. ethical input check
  5. mock model output
  6. ethical output check
  7. structured dict response
- Included type hints, docstrings, user-friendly messages, and standard library only

File created:
- `security.py`

Ready for `demo.py` next when you are.

---

**User**

Now write demo.py that imports from security.py and demonstrates the security features.

Requirements:
- terminal runnable with python demo.py
- print clear section titles
- include these cases:
  1. safe input
  2. too long input
  3. HTML/script-like input that gets sanitized
  4. illegal/harmful request blocked
  5. prompt injection attempt blocked
  6. repeated requests from same user to trigger rate limiting
  7. optional human review flag case
- pretty print returned dictionaries
- keep it simple and readable

---

**Cursor**

I’ll add `demo.py` now to run directly from terminal, import `run_secure_workflow`, and exercise all 7 scenarios with clear section headings and pretty-printed results.

I’ve written `demo.py`; next I’ll run it once to verify it works with `python demo.py` and then report back the result.

Implemented `demo.py` and verified it runs successfully with `python3 demo.py` (also works as `python demo.py` if `python` points to Python 3 on your machine).

What it includes in `demo.py`:

- Imports `run_secure_workflow` from `security.py`
- Clear section titles for each scenario
- Pretty-printed returned dictionaries using `pprint`
- All required cases:
  - 1) safe input
  - 2) too long input
  - 3) HTML/script-like input sanitization
  - 4) illegal/harmful request blocked
  - 5) prompt injection blocked
  - 6) repeated same-user requests triggering rate limiting
  - 7) optional human review flag case

Verification result:

- Script executes end-to-end with exit code `0`
- Output shows expected behavior for each case (including sanitization, blocking, and rate-limit errors)

Next file to build: `test_security.py`.

---

**User**

Now write test_security.py which is Basic tests for the security measures.

Test these:
- valid input passes
- non-string input fails
- empty input fails
- over-length input fails
- sanitize escapes < and >
- harmful content blocked
- prompt injection blocked
- rate limiting works
- workflow safe input returns success
- workflow blocked input returns failure


---

**Cursor**

I’ll create `test_security.py` with straightforward unit tests for each listed case using Python’s standard `unittest`, and then run the tests to confirm they pass.

Implemented `test_security.py` with basic `unittest` coverage for all requested checks.

Included tests:

- valid input passes
- non-string input fails
- empty input fails
- over-length input fails
- sanitize escapes `<` and `>`
- harmful content blocked
- prompt injection blocked
- rate limiting works
- workflow safe input returns success
- workflow blocked input returns failure

File created:
- `test_security.py`

Validation:

- Ran `python3 -m unittest -v test_security.py`
- Result: **10 tests passed**, `OK`

If you want, I can now do a quick final polish pass across all three files for consistent style/messages.

---

**User**

for demo.py, add one more case: empty input
other things remain unchange

---

**Cursor**

I’ll make a minimal update to `demo.py` by adding one extra demo section for empty input and keep everything else unchanged.

I added the new empty-input case with a minimal insertion and left all existing cases/logic intact. I’ll quickly run the demo to confirm it still executes cleanly.

Updated `demo.py` with one additional case for empty input, and left everything else unchanged.

What was added:
- New section:
  - `Extra) Empty input`
  - input: `"   "`
  - user_id: `"empty-user"`

Verification:
- Ran `python3 demo.py`
- Script still runs successfully and the new case returns the expected error response for empty input.

---

**User**

mark empty case as the 3 case instead of marking it as Extra, there are total 8 cases now, the numbers should mark from 1-8, instead of a Extra in it.

---

**Cursor**

I’ll renumber the demo sections so empty input is case 3 and all cases are numbered 1 through 8 consistently.

Updated `demo.py` exactly as requested:

- Empty input is now **case 3**
- All cases are renumbered sequentially from **1 to 8**
- No other logic was changed

I also ran `python3 demo.py` to verify the output shows the new numbering correctly.

---

**User**

 i want a README.md - Security documentation (1-2 pages):
• Short system overview (problem, workflow, key components)
• Threat model
• Security measures implemented
• How to use the security module
• Limitations

---

**Cursor**

I’ll create a concise `README.md` that covers the overview, threat model, implemented controls, usage instructions, and limitations in a clear 1–2 page format.

Created `README.md` with the full security documentation you requested.

It includes:

- Short system overview (problem, workflow, key components)
- Threat model (assets, threats, assumptions)
- Security measures implemented (validation, sanitization, rate limiting, ethical checks, logging)
- How to use the security module (quick start, demo command, test command)
- Limitations (clear educational/prototype constraints)

File added:
- `README.md`

If you want, I can also trim it further to exactly one page style (more compact bullets) for submission formatting.


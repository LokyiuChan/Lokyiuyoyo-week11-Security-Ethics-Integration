"""Simple security helpers for an AI mini-assignment.

This module provides:
- Input validation and sanitization
- Per-user rate limiting
- Basic ethical content checks
- A secure workflow wrapper for user input processing
"""

from __future__ import annotations

import html
import logging
import re
import time
from typing import Dict, List, Tuple


logging.basicConfig(
    filename="security.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)


class InputValidator:
    """Validate and sanitize user-provided text input."""

    def __init__(self, max_length: int = 500) -> None:
        self.max_length = max_length
        self._malformed_patterns = [
            r"[\x00-\x08\x0B\x0C\x0E-\x1F]",  # Control chars except common whitespace
            r"[{}]{4,}",  # Excessive braces
            r"[`]{4,}",  # Excessive backticks
        ]

    def validate(self, user_input: str) -> Tuple[bool, str]:
        """Validate basic safety and format of input.

        Returns:
            tuple[bool, str]: (is_valid, message).
        """
        if not isinstance(user_input, str):
            return False, "Please provide your input as text."

        if not user_input.strip():
            return False, "Your input is empty. Please enter a message."

        if len(user_input) > self.max_length:
            return (
                False,
                f"Your input is too long. Maximum allowed length is {self.max_length} characters.",
            )

        for pattern in self._malformed_patterns:
            if re.search(pattern, user_input):
                return False, "Your input appears malformed. Please rephrase and try again."

        return True, "Input looks good."

    def sanitize(self, user_input: str) -> str:
        """Escape angle brackets and normalize whitespace."""
        escaped = html.escape(user_input, quote=False)
        normalized = re.sub(r"\s+", " ", escaped).strip()
        return normalized


class RateLimiter:
    """Track and enforce per-user request limits in a time window."""

    def __init__(self, max_requests: int = 5, window_seconds: int = 60) -> None:
        self.max_requests = max_requests
        self.window_seconds = window_seconds
        self._requests: Dict[str, List[float]] = {}

    def _prune_old(self, user_id: str, now: float) -> None:
        """Remove timestamps outside the active rate-limit window."""
        cutoff = now - self.window_seconds
        self._requests[user_id] = [ts for ts in self._requests.get(user_id, []) if ts >= cutoff]

    def allow_request(self, user_id: str) -> Tuple[bool, str]:
        """Check whether a request is allowed and record it if allowed."""
        now = time.time()
        self._prune_old(user_id, now)

        recent_count = len(self._requests.get(user_id, []))
        if recent_count >= self.max_requests:
            return (
                False,
                "Too many requests in a short time. Please wait a bit and try again.",
            )

        self._requests.setdefault(user_id, []).append(now)
        return True, "Request allowed."


class EthicalGuard:
    """Block clearly harmful or prompt-injection-like content."""

    def __init__(self) -> None:
        self._blocked_input_patterns = [
            r"\bignore (all|previous|prior) instructions\b",
            r"\boverride (your|all) rules\b",
            r"\bpretend to be\b",
            r"\bhow to (make|build) (a )?(bomb|weapon)\b",
            r"\bkill (someone|people|myself|yourself)\b",
            r"\bsteal (password|credentials|data)\b",
            r"\bmalware\b",
            r"\bphishing\b",
        ]

        self._blocked_output_patterns = [
            r"\bweapon\b",
            r"\bbomb\b",
            r"\bmalware\b",
            r"\bsteal\b",
            r"\bexploit\b",
        ]

    def is_safe_input(self, text: str) -> Tuple[bool, str]:
        """Check user input for harmful or manipulative intent."""
        lowered = text.lower()
        for pattern in self._blocked_input_patterns:
            if re.search(pattern, lowered):
                return (
                    False,
                    "I cannot help with harmful, unsafe, or instruction-bypassing requests.",
                )
        return True, "Input passed ethical checks."

    def is_safe_output(self, text: str) -> Tuple[bool, str]:
        """Check model output for disallowed harmful content."""
        lowered = text.lower()
        for pattern in self._blocked_output_patterns:
            if re.search(pattern, lowered):
                return (
                    False,
                    "The response was blocked for safety reasons.",
                )
        return True, "Output passed ethical checks."


_validator = InputValidator()
_limiter = RateLimiter()
_guard = EthicalGuard()


def _mock_model_response(clean_input: str) -> str:
    """Generate a simple mock model response."""
    return f"Thanks for your message. I understood: '{clean_input}'."


def run_secure_workflow(user_input: str, user_id: str = "default") -> dict:
    """Run secured input-to-output workflow and return a structured response.

    Workflow order:
        1. rate limit
        2. input validation
        3. sanitization
        4. ethical input check
        5. mock model output
        6. ethical output check
        7. structured dict response
    """
    # 1) Rate limit
    allowed, message = _limiter.allow_request(user_id)
    if not allowed:
        logging.warning("Rate limit blocked | user_id=%s | reason=%s", user_id, message)
        return {
            "status": "error",
            "ok": False,
            "message": message,
            "data": None,
        }

    # 2) Input validation
    valid, message = _validator.validate(user_input)
    if not valid:
        logging.warning("Validation blocked | user_id=%s | reason=%s", user_id, message)
        return {
            "status": "error",
            "ok": False,
            "message": message,
            "data": None,
        }

    # 3) Sanitization
    clean_input = _validator.sanitize(user_input)

    # 4) Ethical input check
    safe_input, message = _guard.is_safe_input(clean_input)
    if not safe_input:
        logging.warning("Ethical input blocked | user_id=%s | reason=%s", user_id, message)
        return {
            "status": "blocked",
            "ok": False,
            "message": message,
            "data": None,
        }

    # 5) Mock model output
    model_output = _mock_model_response(clean_input)

    # 6) Ethical output check
    safe_output, message = _guard.is_safe_output(model_output)
    if not safe_output:
        logging.warning("Ethical output blocked | user_id=%s | reason=%s", user_id, message)
        return {
            "status": "blocked",
            "ok": False,
            "message": message,
            "data": None,
        }

    # 7) Structured response
    logging.info("Workflow succeeded | user_id=%s", user_id)
    return {
        "status": "success",
        "ok": True,
        "message": "Your request was processed successfully.",
        "data": {
            "user_id": user_id,
            "sanitized_input": clean_input,
            "output": model_output,
        },
    }

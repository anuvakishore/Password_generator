import secrets
import string

from config import PasswordConfig


AMBIGUOUS_CHARS = set("O0Il1")


def build_pool(config: PasswordConfig) -> str:
    pool = ""
    if config.use_lower:
        pool += string.ascii_lowercase
    if config.use_upper:
        pool += string.ascii_uppercase
    if config.use_digits:
        pool += string.digits
    if config.use_symbols:
        pool += string.punctuation

    if config.exclude_ambiguous:
        pool = "".join(ch for ch in pool if ch not in AMBIGUOUS_CHARS)

    if not pool:
        raise ValueError("Character pool is empty. Enable at least one character type.")

    return pool


def ensure_policy_requirements(config: PasswordConfig, password: str) -> bool:
    checks = []
    if config.use_lower:
        checks.append(any(ch in string.ascii_lowercase for ch in password))
    if config.use_upper:
        checks.append(any(ch in string.ascii_uppercase for ch in password))
    if config.use_digits:
        checks.append(any(ch in string.digits for ch in password))
    if config.use_symbols:
        checks.append(any(ch in string.punctuation for ch in password))
    return all(checks)


def required_character_groups(config: PasswordConfig) -> int:
    return sum([config.use_lower, config.use_upper, config.use_digits, config.use_symbols])


def validate_config(config: PasswordConfig) -> None:
    required_groups = required_character_groups(config)
    if required_groups == 0:
        raise ValueError("Select at least one character type.")
    if config.length < required_groups:
        raise ValueError(
            f"Password length must be at least {required_groups} "
            "for the selected character categories."
        )


def generate_password(config: PasswordConfig) -> str:
    validate_config(config)
    pool = build_pool(config)

    while True:
        candidate = "".join(secrets.choice(pool) for _ in range(config.length))
        if ensure_policy_requirements(config, candidate):
            return candidate


def generate_passwords(config: PasswordConfig, count: int) -> list[str]:
    if count < 1:
        raise ValueError("Count must be greater than 0.")
    return [generate_password(config) for _ in range(count)]

import argparse

from config import PasswordConfig


def ask_yes_no(prompt: str, default: bool = True) -> bool:
    suffix = "[Y/n]" if default else "[y/N]"
    while True:
        raw = input(f"{prompt} {suffix}: ").strip().lower()
        if not raw:
            return default
        if raw in {"y", "yes"}:
            return True
        if raw in {"n", "no"}:
            return False
        print("Please enter yes or no.")


def prompt_positive_int(prompt: str, default: int) -> int:
    while True:
        raw = input(f"{prompt} (default {default}): ").strip()
        if not raw:
            return default
        try:
            value = int(raw)
        except ValueError:
            print("Please enter a valid whole number.")
            continue
        if value < 1:
            print("Please enter a number greater than 0.")
            continue
        return value


def interactive_inputs() -> tuple[PasswordConfig, int]:
    length = prompt_positive_int("Password length", 12)
    count = prompt_positive_int("How many passwords to generate", 1)

    use_lower = ask_yes_no("Include lowercase letters?", True)
    use_upper = ask_yes_no("Include uppercase letters?", True)
    use_digits = ask_yes_no("Include digits?", True)
    use_symbols = ask_yes_no("Include symbols?", True)

    config = PasswordConfig(
        length=length,
        use_lower=use_lower,
        use_upper=use_upper,
        use_digits=use_digits,
        use_symbols=use_symbols,
        exclude_ambiguous=True,
    )
    return config, count


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Generate strong random passwords.")
    parser.add_argument("--length", type=int, default=12, help="Password length (default: 12)")
    parser.add_argument("--no-lower", action="store_true", help="Disable lowercase letters")
    parser.add_argument("--no-upper", action="store_true", help="Disable uppercase letters")
    parser.add_argument("--no-digits", action="store_true", help="Disable digits")
    parser.add_argument("--no-symbols", action="store_true", help="Disable symbols")
    parser.add_argument(
        "--allow-ambiguous",
        action="store_true",
        help="Allow ambiguous characters (O, 0, I, l, 1)",
    )
    parser.add_argument("--count", type=int, default=1, help="Number of passwords to generate")
    parser.add_argument("--copy", action="store_true", help="Copy output to clipboard")
    parser.add_argument("--interactive", action="store_true", help="Run interactive prompts")
    return parser.parse_args()


def should_use_interactive(args: argparse.Namespace) -> bool:
    return args.interactive or (
        args.length == 12
        and args.count == 1
        and not args.no_lower
        and not args.no_upper
        and not args.no_digits
        and not args.no_symbols
        and not args.allow_ambiguous
        and not args.copy
    )


def config_count_and_copy_from_args(args: argparse.Namespace) -> tuple[PasswordConfig, int, bool]:
    if should_use_interactive(args):
        config, count = interactive_inputs()
        return config, count, False

    if args.count < 1:
        raise ValueError("--count must be greater than 0.")

    return PasswordConfig(
        length=args.length,
        use_lower=not args.no_lower,
        use_upper=not args.no_upper,
        use_digits=not args.no_digits,
        use_symbols=not args.no_symbols,
        exclude_ambiguous=not args.allow_ambiguous,
    ), args.count, args.copy

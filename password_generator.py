#!/usr/bin/env python3
"""CLI entrypoint for the password generator project."""

from clipboard import maybe_copy_to_clipboard
from cli import config_count_and_copy_from_args, parse_args
from generator import generate_passwords


def main() -> None:
    try:
        args = parse_args()
        config, count, copy_enabled = config_count_and_copy_from_args(args)
        passwords = generate_passwords(config, count)
    except ValueError as error:
        print(f"Input error: {error}")
        return

    if count == 1:
        output = passwords[0]
        print(f"\nGenerated password:\n{output}\n")
        maybe_copy_to_clipboard(output, copy_enabled)
        return

    output = "\n".join(passwords)
    print("\nGenerated passwords:")
    for idx, password in enumerate(passwords, start=1):
        print(f"{idx}. {password}")
    print()
    maybe_copy_to_clipboard(output, copy_enabled)


if __name__ == "__main__":
    main()

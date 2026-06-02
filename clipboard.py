def maybe_copy_to_clipboard(text: str, enabled: bool) -> None:
    if not enabled:
        return

    try:
        import pyperclip  # type: ignore
    except ImportError:
        print("pyperclip is not installed, so clipboard copy was skipped.")
        print("Install it with: pip install pyperclip")
        return

    pyperclip.copy(text)
    print("Copied output to clipboard.")

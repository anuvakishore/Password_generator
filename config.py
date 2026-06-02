from dataclasses import dataclass


@dataclass
class PasswordConfig:
    length: int
    use_lower: bool
    use_upper: bool
    use_digits: bool
    use_symbols: bool
    exclude_ambiguous: bool

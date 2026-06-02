# Password Generator - Python

A CLI-based tool that generates strong randomized passwords based on user input.

## Features

- Interactive mode for guided input
- Non-interactive CLI flags for quick generation
- Character filtering (lowercase, uppercase, digits, symbols)
- Option to generate multiple passwords (`--count`)
- Modular code structure for easier maintenance
- Input validation with user-friendly error messages

## Project Structure

- `password_generator.py` - main entrypoint
- `cli.py` - CLI arguments and interactive prompts
- `generator.py` - password generation logic and validation
- `clipboard.py` - optional clipboard integration
- `config.py` - shared password configuration model

## Run

```bash
python password_generator.py
```

Running without extra flags launches a terminal prompt flow where users can choose
length, character categories, number of passwords, and clipboard copy.

## Interactive Mode

```bash
python password_generator.py --interactive
```

## Example with Flags

```bash
python password_generator.py --length 16 --no-symbols --copy
```

## Generate Multiple Passwords

```bash
python password_generator.py --length 14 --count 5
```

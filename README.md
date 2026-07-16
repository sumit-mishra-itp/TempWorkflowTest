# Secure Password Generator

A command-line tool for generating secure random passwords with customizable options.

## Features

- Generate passwords of any length
- Toggle character types:
  - Lowercase letters (a-z)
  - Uppercase letters (A-Z)
  - Digits (0-9)
  - Special characters (!@#$%^&*...)
- Simple command-line interface
- Comprehensive unit tests

## Installation

1. Clone this repository
2. No external dependencies required (uses Python standard library)

## Usage

### Basic usage (default 12-character password with all character types):

```bash
python cli.py
```

### Custom length:

```bash
python cli.py --length 20
```

### Exclude character types:

```bash
# No special characters
python cli.py --no-special

# Only lowercase and digits
python cli.py --no-uppercase --no-special
```

### Command-line options:

- `-l, --length`: Password length (default: 12)
- `--no-lowercase`: Exclude lowercase letters
- `--no-uppercase`: Exclude uppercase letters
- `--no-digits`: Exclude digits
- `--no-special`: Exclude special characters

## Running Tests

```bash
python -m unittest test_password_generator.py
```

## Requirements

- Python 3.6 or higher

## License

MIT

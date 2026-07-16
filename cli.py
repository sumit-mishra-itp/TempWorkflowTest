import argparse
from password_generator import PasswordGenerator

def main():
    parser = argparse.ArgumentParser(description='Generate a secure random password')
    parser.add_argument('-l', '--length', type=int, default=12, help='Password length (default: 12)')
    parser.add_argument('--no-lowercase', action='store_true', help='Exclude lowercase letters')
    parser.add_argument('--no-uppercase', action='store_true', help='Exclude uppercase letters')
    parser.add_argument('--no-digits', action='store_true', help='Exclude digits')
    parser.add_argument('--no-special', action='store_true', help='Exclude special characters')
    
    args = parser.parse_args()
    
    generator = PasswordGenerator()
    
    try:
        password = generator.generate(
            length=args.length,
            use_lowercase=not args.no_lowercase,
            use_uppercase=not args.no_uppercase,
            use_digits=not args.no_digits,
            use_special=not args.no_special
        )
        print(f"Generated password: {password}")
    except ValueError as e:
        print(f"Error: {e}")
        return 1
    
    return 0

if __name__ == '__main__':
    exit(main())

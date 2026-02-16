import sys
from check import Check
from rich import print

def main():
    # Ensure the user provided a password argument
    if len(sys.argv) < 2:
        print("[red]Usage: python main.py <password>[/red]")
        sys.exit(1)

    # Retrieve the password from the command-line argument
    password = sys.argv[1]

    # Instantiate the Check class with the provided password
    checker = Check(password)

    # Query the Have I Been Pwned API to determine if the password has been compromised
    count = checker.is_pwned()

    # Display the result in the terminal with clear visual indicators
    if count:
        print(f"[red]⚠️ Password compromised {count} times![/red]")
    else:
        print("[green]✅ Password not found in known breaches.[/green]")

# Standard entry point for script execution
if __name__ == "__main__":
    main()

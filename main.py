import sys
import hashlib
import requests
from rich import print
from math import log2
import string


class PasswordChecker:

    def __init__(self, password):
        self.password = password

    # ------------------------
    # ENTROPY FUNCTION
    # ------------------------
    def password_entropy(self):
        R = 0

        if any(c in string.ascii_lowercase for c in self.password):
            R += 26
        if any(c in string.ascii_uppercase for c in self.password):
            R += 26
        if any(c in string.digits for c in self.password):
            R += 10
        if any(c in string.punctuation for c in self.password):
            R += 32

        L = len(self.password)

        if R == 0:
            return 0

        return L * log2(R)

    # ------------------------
    # HAVE I BEEN PWNED FUNCTION
    # ------------------------
    def check_pwned(self):
        sha1 = hashlib.sha1(self.password.encode()).hexdigest().upper()
        prefix = sha1[:5]
        suffix = sha1[5:]

        url = f"https://api.pwnedpasswords.com/range/{prefix}"

        response = requests.get(url)

        if response.status_code != 200:
            raise RuntimeError("Error fetching data from HIBP API")

        hashes = response.text.splitlines()

        for line in hashes:
            hash_suffix, count = line.split(":")
            if hash_suffix == suffix:
                return int(count)

        return 0


def main():
    if len(sys.argv) < 2:
        print("[red]Usage: python main.py <password>[/red]")
        sys.exit(1)

    password = sys.argv[1].strip()
    checker = PasswordChecker(password)

    # Entropy
    entropy = checker.password_entropy()
    print(f"[blue]Entropy: {entropy:.2f} bit[/blue]")

    # Pwned check
    count = checker.check_pwned()

    if count:
        print(f"[red]⚠️ Password compromised {count} times![/red]")
    else:
        print("[green]✅ Password not found in known breaches.[/green]")


if __name__ == "__main__":
    main()
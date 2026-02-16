import hashlib
import requests

class Check:
    """
    Class to check if a password has been compromised
    using the Have I Been Pwned Pwned Passwords API.
    """

    def __init__(self, password):
        """
        Initialize the object with the password to check.
        Compute the SHA1 hash and split it into prefix and suffix
        for verification via k-Anonymity.
        """
        
        # Compute SHA1 hash of the password (uppercase, as required by HIBP)
        self.sha1 = hashlib.sha1(password.encode('utf-8')).hexdigest().upper()

        # Split the hash into prefix (first 5 characters) and suffix (rest)
        # Prefix is sent to the API; suffix is compared locally
        self.prefix = self.sha1[:5]
        self.suffix = self.sha1[5:]

        # Construct the HIBP API endpoint using the prefix
        self.endpoint = f"https://api.pwnedpasswords.com/range/{self.prefix}"

    def is_pwned(self):
        """
        Check if the password has been compromised.
        Returns the number of times it appears in breaches,
        or 0 if not found.
        """
        # Send GET request to the HIBP API
        response = requests.get(self.endpoint)

        # Handle potential errors from the API
        if response.status_code != 200:
            raise RuntimeError(f"API Error: {response.status_code}")

        # Split the response by lines (each line is 'hash_suffix:count')
        hashes = response.text.splitlines()
        for line in hashes:
            hash_suffix, count = line.split(":")
            if hash_suffix == self.suffix:
                return int(count)

        # If suffix not found, password is not compromised
        return 0

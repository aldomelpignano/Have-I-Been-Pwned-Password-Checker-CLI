# Have I Been Pwned Password Checker CLI

A command-line tool to verify if a password has been compromised using the [Have I Been Pwned](https://haveibeenpwned.com/?utm_source=chatgpt.com) Pwned Passwords database. This tool emphasizes privacy by using the k-Anonymity method, ensuring that the full password is never transmitted over the network.

---

## Features

- Check a single password against known data breaches    
- Uses SHA1 hashing and k-Anonymity for secure queries
- Provides clear terminal output indicating if a password is compromised

---

## Installation

1. Clone the repository:    

```bash
git clone https://github.com/aldomelpignano/Have-I-Been-Pwned-Password-Checker-CLI.git
cd Have-I-Been-Pwned-Password-Checker-CLI/src
```

2. Install the required dependencies:
   
```bash
pip install -r requirements.txt
```

3. Make the script executable:

```bash
`chmod +x checkpassword`
```

---

## Usage

Run the tool from the command line:

```bash
python main.py [password]
```
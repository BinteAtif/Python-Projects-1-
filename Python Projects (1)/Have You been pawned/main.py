import hashlib
import requests

password = input("Check Password: ")

sha1 = hashlib.sha1(password.encode("utf-8")).hexdigest().upper()
prefix = sha1[:5]
suffix = sha1[5:]

url = "https://api.pwnedpasswords.com/range/"

headers = {
    "User-Agent": "HIBP-Password-Checker"
}

response = requests.get(f"{url}{prefix}", headers=headers, timeout=10)
response.raise_for_status()

hashes = response.text.splitlines()

found = False
for line in hashes:
    hash_suffix, count = line.split(":")
    if hash_suffix == suffix:
        print(f"Password found {count} times in data breaches.")
        found = True
        break

if not found:
    print("Password not found in any known data breaches.")

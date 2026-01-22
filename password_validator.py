
while True:
    password = input("Enter password.................")
    upper = len(re.findall(r"[A-Z]",password)) >= 2
    lower = len(re.findall(r"[a-z]",password)) >= 2
    special = len(re.findall(r"[!@#$%^&*_+=-]",password)) >= 2
    digit = len(re.findall(r"[0-9]",password)) >= 2

    if len(password) >= 12 and upper and lower  and special and digit:
        print("Valid password 💯")
    else:
        print("Invalid password ❌ ")

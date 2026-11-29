email = " Hamza.Ali@Gmail.com "

clean = email.strip().lower()
print(clean)

print("@" in clean)
print(clean.endswith(".com"))

at = clean.index("@")
print(at)

username = clean[:at]
print(username)
#username using f-string
print(f"Username: {username}")
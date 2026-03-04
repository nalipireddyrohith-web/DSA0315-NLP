import re

text = "Hello! My phone number is 7569212277 and my email is surendra933@gmail.com"

print("Original Text:", text)

# Find phone number
print("Phone number found:", re.search(r"\d{10}", text).group())

# Find email
print("Email found:", re.search(r"\S+@\S+\.\S+", text).group())

# Find capital words
print("Capital words:", re.findall(r"\b[A-Z][a-z]*", text))

# Replace digits with *
print("Masked text:", re.sub(r"\d", "*", text))

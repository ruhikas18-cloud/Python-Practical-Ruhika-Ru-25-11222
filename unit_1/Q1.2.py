import re

paragraph = input("Enter a paragraph: ")
password = input("Enter a candidate password: ")

# Word and sentence count
words = paragraph.split()
sentences = re.split(r'[.!?]+', paragraph)
sentences = [s for s in sentences if s.strip()]

print("\n===== TEXT ANALYSIS =====")
print("Total words:", len(words))
print("Total sentences:", len(sentences))
print("Total characters:", len(paragraph))

# Character breakdown
print("Uppercase:", sum(c.isupper() for c in paragraph))
print("Lowercase:", sum(c.islower() for c in paragraph))
print("Digits:", sum(c.isdigit() for c in paragraph))
print("Spaces:", paragraph.count(" "))
print("Special symbols:", sum(not c.isalnum() and not c.isspace() for c in paragraph))

# Palindrome words
palindromes = []
for word in words:
    clean = word.strip(".,!?;:").lower()
    if len(clean) > 1 and clean == clean[::-1]:
        palindromes.append(clean)

print("Palindrome words:", palindromes)

# Reversed words
print("Reversed words:")
for word in words:
    print(word[::-1], end=" ")

# Mask email and phone numbers
masked = re.sub(
    r'[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}',
    lambda m: m.group()[0] + "***@" + m.group().split("@")[1],
    paragraph
)

masked = re.sub(
    r'\b\d{10}\b',
    lambda m: m.group()[:2] + "******" + m.group()[-2:],
    masked
)

print("\n\nMasked preview:", masked)

# Password security check
print("\n===== PASSWORD AUDIT =====")

rules = [
    len(password) >= 10,
    any(c.isupper() for c in password) and any(c.islower() for c in password),
    any(c.isdigit() for c in password),
    any(not c.isalnum() and not c.isspace() for c in password),
    " " not in password
]

names = [
    "Minimum 10 characters",
    "Uppercase and lowercase",
    "At least one digit",
    "At least one special symbol",
    "No spaces"
]

score = 0

for name, result in zip(names, rules):
    if result:
        print(name, ": Passed")
        score += 1
    else:
        print(name, ": Failed")

print("Password Strength Score:", score, "/5")
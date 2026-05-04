import re

print("🔐 Password Strength Checker 🔐")

password = input("Enter your password: ")

score = 0

# Step 1: Length check
if len(password) >= 8:
    score += 1

# Step 2: Uppercase letter
if re.search(r"[A-Z]", password):
    score += 1

# Step 3: Lowercase letter
if re.search(r"[a-z]", password):
    score += 1

# Step 4: Number
if re.search(r"[0-9]", password):
    score += 1

# Step 5: Special character
if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
    score += 1

# Final Result
if score <= 2:
    print("❌ Weak Password")
    print("Suggestion: Use uppercase, number & special character")
elif score == 3 or score == 4:
    print("⚠️ Medium Password")
    print("Suggestion: Add more complexity")
else:
    print("✅ Strong Password")
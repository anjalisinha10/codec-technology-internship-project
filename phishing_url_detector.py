import re

print("🔐 Phishing URL Detector 🔐")

url = input("Enter website URL: ")

score = 0

# Rule 1: HTTPS check
if not url.startswith("https://"):
    score += 1

# Rule 2: IP address check
if re.search(r"\d+\.\d+\.\d+\.\d+", url):
    score += 2

# Rule 3: @ symbol check
if "@" in url:
    score += 2

# Rule 4: URL length check
if len(url) > 75:
    score += 1

# Rule 5: Hyphen check
if url.count("-") > 3:
    score += 1

# Result
if score <= 1:
    print("✅ Safe Website")
elif score <= 3:
    print("⚠️ Suspicious Website")
else:
    print("❌ Phishing Website")
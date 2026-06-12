import re

print("=" * 50)
print("      SYSTEM VULNERABILITY CHECKLIST")
print("=" * 50)

score = 0

# Password Check
password = input("\nEnter your password: ")

if len(password) < 8:
    print("❌ Weak: Password should be at least 8 characters.")
    score += 1

if not re.search(r"[A-Z]", password):
    print("❌ Weak: Add at least one uppercase letter.")
    score += 1

if not re.search(r"[a-z]", password):
    print("❌ Weak: Add at least one lowercase letter.")
    score += 1

if not re.search(r"\d", password):
    print("❌ Weak: Add at least one number.")
    score += 1

if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
    print("❌ Weak: Add at least one special character.")
    score += 1

# Software Update Check
update = input("\nIs your operating system updated? (yes/no): ").lower()

if update == "no":
    print("⚠ Update your operating system immediately.")
    score += 1

# Antivirus Check
antivirus = input("Is antivirus installed? (yes/no): ").lower()

if antivirus == "no":
    print("⚠ Install a trusted antivirus solution.")
    score += 1

# Public WiFi
wifi = input("Do you frequently use public WiFi? (yes/no): ").lower()

if wifi == "yes":
    print("⚠ Avoid sensitive transactions on public WiFi.")
    score += 1

# MFA
mfa = input("Is Multi-Factor Authentication enabled? (yes/no): ").lower()

if mfa == "no":
    print("⚠ Enable Multi-Factor Authentication (MFA).")
    score += 1

print("\n" + "=" * 50)

if score == 0:
    print("✅ Excellent! No major vulnerabilities found.")
elif score <= 3:
    print("⚠ Moderate Risk: Improve your security practices.")
else:
    print("❌ High Risk: Your system has multiple vulnerabilities.")

print("=" * 50)
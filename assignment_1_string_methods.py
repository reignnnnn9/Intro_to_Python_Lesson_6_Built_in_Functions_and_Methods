print("=== Text Cleaning ===")
email = input("Input: ")
clean_email = email.strip().lower()
print(f"Cleaned email: {clean_email}")
print(f"Valid: {'@' in email}")


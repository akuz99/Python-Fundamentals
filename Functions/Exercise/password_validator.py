def password_validator(current_password: str) -> None:
    is_valid = True

    if len(current_password) < 6 or len(current_password) > 10:
        print("Password must be between 6 and 10 characters")
        is_valid = False
    if not current_password.isalnum():
        print("Password must consist only of letters and digits")
        is_valid = False
    if  sum(char.isdigit() for char in current_password) < 2:
        print("Password must have at least 2 digits")
        is_valid = False
    if is_valid:
        print("Password is valid")


password = input()
password_validator(password)


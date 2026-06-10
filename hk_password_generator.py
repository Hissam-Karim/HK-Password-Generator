import random
import string

# ================= COLORS =================

RED = "\033[91m"
YELLOW = "\033[93m"
GREEN = "\033[92m"
CYAN = "\033[96m"
RESET = "\033[0m"

# ============== CHARACTER SETS ==============

LOWERCASE = string.ascii_lowercase
UPPERCASE = string.ascii_uppercase
NUMBERS = string.digits
SYMBOLS = string.punctuation

selected_features = []


# ================= FUNCTIONS =================

def get_password_length():

    while True:

        try:

            length = int(input("\nEnter password length (8+): "))

            if length >= 8:
                return length

            print(
                RED +
                "Password must be at least 8 characters."
                + RESET
            )

        except ValueError:

            print(
                RED +
                "Please enter a valid number."
                + RESET
            )


def select_features():

    while True:

        print("\n" + "-" * 26)
        print(" SELECT PASSWORD FEATURES")
        print("-" * 26)

        print(
            f"[1] Lowercase {'✓' if 'Lowercase' in selected_features else ''}"
        )

        print(
            f"[2] Uppercase {'✓' if 'Uppercase' in selected_features else ''}"
        )

        print(
            f"[3] Numbers   {'✓' if 'Numbers' in selected_features else ''}"
        )

        print(
            f"[4] Symbols   {'✓' if 'Symbols' in selected_features else ''}"
        )

        print("\n[0] Generate Password")

        choice = input("\nChoice: ")

        if choice == "1":

            if "Lowercase" in selected_features:
                selected_features.remove("Lowercase")
            else:
                selected_features.append("Lowercase")

        elif choice == "2":

            if "Uppercase" in selected_features:
                selected_features.remove("Uppercase")
            else:
                selected_features.append("Uppercase")

        elif choice == "3":

            if "Numbers" in selected_features:
                selected_features.remove("Numbers")
            else:
                selected_features.append("Numbers")

        elif choice == "4":

            if "Symbols" in selected_features:
                selected_features.remove("Symbols")
            else:
                selected_features.append("Symbols")

        elif choice == "0":

            if len(selected_features) == 0:

                print(
                    RED +
                    "\nSelect at least one feature."
                    + RESET
                )

                continue

            break

        else:

            print(
                RED +
                "\nInvalid choice."
                + RESET
            )


def generate_password(length):

    characters = ""
    password = []

    if "Lowercase" in selected_features:

        characters += LOWERCASE
        password.append(random.choice(LOWERCASE))

    if "Uppercase" in selected_features:

        characters += UPPERCASE
        password.append(random.choice(UPPERCASE))

    if "Numbers" in selected_features:

        characters += NUMBERS
        password.append(random.choice(NUMBERS))

    if "Symbols" in selected_features:

        characters += SYMBOLS
        password.append(random.choice(SYMBOLS))

    remaining = length - len(password)

    for _ in range(remaining):

        password.append(
            random.choice(characters)
        )

    random.shuffle(password)

    return "".join(password)


def check_password_strength(password):

    score = 0

    if len(password) >= 12:
        score += 1

    if any(char.islower() for char in password):
        score += 1

    if any(char.isupper() for char in password):
        score += 1

    if any(char.isdigit() for char in password):
        score += 1

    if any(char in string.punctuation for char in password):
        score += 1

    if score <= 2:
        return "Weak", RED

    elif score <= 4:
        return "Medium", YELLOW

    else:
        return "Strong", GREEN


# ================= MAIN =================

def main():

    while True:

        print(
            CYAN +
            "\n=================================="
            "\n|   HK PASSWORD GENERATOR V1.0   |"
            "\n=================================="
            + RESET
        )

        selected_features.clear()

        length = get_password_length()

        select_features()

        if length < len(selected_features):

            print(
                RED +
                f"\nPassword length must be at least {len(selected_features)} characters."
                + RESET
            )

            continue

        password = generate_password(length)

        strength, color = check_password_strength(password)

        print("\n" + "-" * 20)
        print(" GENERATED PASSWORD")
        print("-" * 20)

        print(
            CYAN +
            password +
            RESET
        )

        print(
            color +
            f"\nPassword Strength : {strength}"
            + RESET
        )

        again = input(
            "\nGenerate another password? (Y/N) : "
        ).lower()

        if again != "y":

            print(
                CYAN +
                "\nThank you for using HK Password Generator!"
                + RESET
            )

            break


main()
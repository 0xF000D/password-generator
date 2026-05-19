from rich.console import Console
import questionary
import pyperclip
from utils.constants import *
from utils.passwordGenerator import generate_memorable_password, generate_random_password
from utils.validate import MemorablePasswordLengthValidator, RandomPasswordLengthValidator

console = Console()

def main():
    console.print("Welcome to your own Password generator", style="bold blue")
    
    # Choose password type
    password_type = questionary.select(
        "Please choose password type:",
        choices=[RANDOM_PASSWORD_TYPE, MEMORABLE_PASSWORD_TYPE],
        default=RANDOM_PASSWORD_TYPE
    ).ask()

    if password_type == RANDOM_PASSWORD_TYPE:
        # Random password length
        random_password_length = questionary.text(
            "Enter password length (8-100):",
            default=f"{RANDOM_PASSWORD_DEFAULT_LENGTH}",
            validate=RandomPasswordLengthValidator,
        ).ask()

        # Convert to integer
        random_password_length = int(random_password_length)

        # Inlcude numbers in the password?
        include_numbers = questionary.confirm("Include numbers in the password?").ask()

        # Inlcude symbols in the password?
        include_symbols = questionary.confirm("Include symbols in the password?").ask()

        # Generate random password
        random_password = generate_random_password(random_password_length, {
            "includeNumbers": include_numbers,
            "includeSymbols": include_symbols
        })

        try:
            # Copy the password to clipboard
            pyperclip.copy(random_password)

            # Success message
            console.print("Password copied to clipboard", style="bold green")
        except pyperclip.PyperclipException:
            # For headless linux environments such as docker container
            # or a remote SSH session, sometimes the dependency is missing
            # because there is no system clipboard to talk to
            console.print("[red]Note: Could not copy to clipboard (System dependency missing).[/red]")
            console.print(f"Generated password: {random_password}", style="bold green")
    elif password_type == MEMORABLE_PASSWORD_TYPE:
        # Memorable password length (number of words)
        memorable_password_length = questionary.text(
            "How many words do you want in the password (3-15):",
            default=f"{MEMORABLE_PASSWORD_DEFAULT_NUM_WORDS}",
            validate=MemorablePasswordLengthValidator,
        ).ask()

        # Convert to integer
        memorable_password_length = int(memorable_password_length)

        # Inlcude numbers in the password?
        capitalize_first_letters = questionary.confirm("Capitalize first letter of each word?").ask()

        # Generate memorable password
        memorable_password = generate_memorable_password(memorable_password_length, capitalize_first_letters)

        try:
            # Copy the password to clipboard
            pyperclip.copy(memorable_password)

            # Success message
            console.print("Password copied to clipboard", style="bold green")
        except pyperclip.PyperclipException:
            # For headless linux environments such as docker container
            # or a remote SSH session, sometimes the dependency is missing
            # because there is no system clipboard to talk to
            console.print("Note: Could not copy to clipboard (System dependency missing).", style="bold red")
            console.print(f"Generated password: {memorable_password}", style="bold green")


if __name__ == "__main__":
    main()
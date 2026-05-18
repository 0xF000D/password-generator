from questionary import Validator, ValidationError
from .constants import *

class RandomPasswordLengthValidator(Validator):
    def validate(self, document):
        try:
            value = int(document.text)
            if value < RANDOM_PASSWORD_MIN_LENGTH or value > RANDOM_PASSWORD_MAX_LENGTH:
                raise ValidationError(
                    message=f"Password must be between {RANDOM_PASSWORD_MIN_LENGTH} and {RANDOM_PASSWORD_MAX_LENGTH} characters.",
                    cursor_position=len(document.text),
                )
        except ValueError:
            raise ValidationError(
                message=f"Please enter a valid number between {RANDOM_PASSWORD_MIN_LENGTH} and {RANDOM_PASSWORD_MAX_LENGTH}",
                cursor_position=len(document.text),
            )

class MemorablePasswordLengthValidator(Validator):
    def validate(self, document):
        try:
            value = int(document.text)
            if value < MEMORABLE_PASSWORD_MIN_NUM_WORDS or value > MEMORABLE_PASSWORD_MAX_NUM_WORDS:
                raise ValidationError(
                    message=f"Password can contain between {MEMORABLE_PASSWORD_MIN_NUM_WORDS} and {MEMORABLE_PASSWORD_MAX_NUM_WORDS} words.",
                    cursor_position=len(document.text),
                )
        except ValueError:
            raise ValidationError(
                message=f"Please enter a valid number between {MEMORABLE_PASSWORD_MIN_NUM_WORDS} and {MEMORABLE_PASSWORD_MAX_NUM_WORDS}",
                cursor_position=len(document.text),
            )
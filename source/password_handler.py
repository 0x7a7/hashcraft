
import io
from source.engine import HashEngine


class PasswordHandler:

    @staticmethod
    def process_password(password):

        if not password:
            raise ValueError("Password cannot be empty.")

        password_bytes = password.encode("utf-8")

        return HashEngine.generate_hashes(
            io.BytesIO(password_bytes)
        )

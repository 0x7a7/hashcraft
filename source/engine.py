
import hashlib
import secrets

CHUNK_SIZE = 1024 * 1024  # 1 MB
PBKDF2_ITERATIONS = 600_000
PBKDF2_SALT_SIZE = 16


class HashEngine:

    @staticmethod
    def create_hashers():
        return {
            "MD5": hashlib.md5(),
            "SHA-1": hashlib.sha1(),
            "SHA-256": hashlib.sha256(),
            "SHA-512": hashlib.sha512()
        }

    @staticmethod
    def generate_hashes(data_stream):
        hashers = HashEngine.create_hashers()

        # Read data in chunks without creating a temporary file.
        while True:
            chunk = data_stream.read(CHUNK_SIZE)

            if not chunk:
                break

            for hasher in hashers.values():
                hasher.update(chunk)

        results = {
            name: hasher.hexdigest()
            for name, hasher in hashers.items()
        }

        # PBKDF2 uses the SHA-256 digest as its input.
        # This avoids loading an entire large file into memory.
        sha256_digest = hashers["SHA-256"].digest()

        salt = secrets.token_bytes(PBKDF2_SALT_SIZE)

        pbkdf2_result = hashlib.pbkdf2_hmac(
            "sha256",
            sha256_digest,
            salt,
            PBKDF2_ITERATIONS,
            dklen=32
        )

        results["PBKDF2-HMAC-SHA256"] = {
            "hash": pbkdf2_result.hex(),
            "salt": salt.hex(),
            "iterations": PBKDF2_ITERATIONS
        }

        return results

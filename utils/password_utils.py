
import hashlib
import secrets


def hash_password(password):

    salt = secrets.token_hex(16)

    hashed = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        salt.encode(),
        600000
    ).hex()

    return f"pbkdf2_sha256$600000${salt}${hashed}"


def verify_password(password, stored_password):

    try:
        algorithm, iterations, salt, stored_hash = stored_password.split("$")

        if algorithm != "pbkdf2_sha256":
            return False

        new_hash = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode(),
            salt.encode(),
            int(iterations)
        ).hex()

        return secrets.compare_digest(new_hash, stored_hash)

    except (ValueError, TypeError):
        return False
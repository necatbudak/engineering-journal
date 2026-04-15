"""Sign and verify a payload with HMAC-SHA256 in constant time."""
import hashlib
import hmac


def sign(secret: bytes, payload: bytes) -> str:
    return hmac.new(secret, payload, hashlib.sha256).hexdigest()


def verify(secret: bytes, payload: bytes, signature: str) -> bool:
    expected = sign(secret, payload)
    return hmac.compare_digest(expected, signature)


if __name__ == "__main__":
    key = b"local-demo-key"
    message = b"session revoked"
    mac = sign(key, message)
    print(mac, verify(key, message, mac))
# Reviewed 2026-04-15

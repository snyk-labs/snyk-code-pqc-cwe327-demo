"""Key generation helpers. Each function uses a primitive outside the
post-quantum-ready guidance (RSA/DH < 3072 bits, curves other than
P-384/P-521, DSA, EdDSA)."""
from cryptography.hazmat.primitives.asymmetric import dh, dsa, ec, ed25519, rsa


def rsa_key():
    # RSA below 3072 bits
    return rsa.generate_private_key(public_exponent=65537, key_size=2048)


def ec_key():
    # Elliptic curve other than P-384 / P-521
    return ec.generate_private_key(ec.SECP256R1())


def dsa_key():
    # DSA
    return dsa.generate_private_key(key_size=2048)


def eddsa_key():
    # EdDSA
    return ed25519.Ed25519PrivateKey.generate()


def dh_parameters():
    # Diffie-Hellman below 3072 bits
    return dh.generate_parameters(generator=2, key_size=2048)


GENERATORS = {
    "rsa": rsa_key,
    "ec": ec_key,
    "dsa": dsa_key,
    "ed25519": eddsa_key,
}

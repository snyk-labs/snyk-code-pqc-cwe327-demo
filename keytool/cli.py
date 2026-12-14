"""Tiny CLI that generates a key pair and saves it, passphrase-protected."""
import argparse
import getpass
import os
import sys

from cryptography.hazmat.primitives import serialization

from .keys import GENERATORS


def save(key, name, passphrase):
    pem = key.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.PKCS8,
        encryption_algorithm=serialization.BestAvailableEncryption(passphrase),
    )
    fd = os.open(f"{name}.pem", os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(fd, "wb") as f:
        f.write(pem)


def main(argv=None):
    p = argparse.ArgumentParser(prog="keytool", description="Generate a key pair")
    p.add_argument("algorithm", choices=sorted(GENERATORS))
    p.add_argument("name", help="output file name (without extension)")
    args = p.parse_args(argv)

    passphrase = getpass.getpass("Passphrase: ").encode()
    if not passphrase:
        print("Passphrase required", file=sys.stderr)
        return 1
    save(GENERATORS[args.algorithm](), os.path.basename(args.name), passphrase)
    print(f"Wrote {os.path.basename(args.name)}.pem")
    return 0

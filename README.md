# keytool: CWE-327 scan demo

A tiny CLI that generates key pairs. It deliberately uses algorithms and sizes
that Snyk Code reports as low-severity CWE-327 findings (rule
`python/NonPqcEncryption`), and is otherwise written to scan clean.

| Category | Where |
|---|---|
| RSA below 3072 bits | `keytool/keys.py` `rsa_key` |
| Diffie-Hellman below 3072 bits | `keytool/keys.py` `dh_parameters` |
| Curve other than P-384/P-521 | `keytool/keys.py` `ec_key` |
| DSA | `keytool/keys.py` `dsa_key` |
| EdDSA | `keytool/keys.py` `eddsa_key` |

## Scan it

```bash
snyk code test
```

## Run it

```bash
pip install -r requirements.txt
python -m keytool rsa mykey
```

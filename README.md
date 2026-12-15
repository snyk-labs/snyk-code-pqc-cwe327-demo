# keytool: CWE-327 scan demo

A tiny CLI that generates key pairs. It deliberately uses algorithms and sizes
that Snyk Code reports as low-severity CWE-327 findings (rule
`python/NonPqcEncryption`), and is otherwise written to scan clean.

This repository is closed to public contributions.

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

## Expected results

Snyk Code should report **5 issues, all Low severity**, all from rule
`python/NonPqcEncryption` (CWE-327), one per function in `keytool/keys.py`:

| Line | Function | Finding |
|---|---|---|
| 9 | `rsa_key` | RSA key below 3072 bits |
| 14 | `ec_key` | Curve other than P-384/P-521 |
| 19 | `dsa_key` | DSA |
| 24 | `eddsa_key` | EdDSA |
| 29 | `dh_parameters` | Diffie-Hellman below 3072 bits |

There should be no Medium or High findings. Line numbers may shift if the file
is edited. To see the raw output, run `snyk code test --json`. Findings appear
as level `note` in SARIF, which Snyk shows as Low.

Last verified with Snyk CLI 1.1308.3 (December 2026). Rule names and severities
can change as Snyk Code updates, so treat this as a guide rather than a
guarantee.

## Run it

```bash
pip install -r requirements.txt
python -m keytool rsa mykey
```

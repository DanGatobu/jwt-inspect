# jwt-inspect

Decode a JWT from the command line. Prints the header and payload and turns `iat`, `nbf` and `exp` into dates. No dependencies.

```bash
python jwtinspect.py eyJhbGciOi...
echo "$TOKEN" | python jwtinspect.py
```

Decoding is not verifying. This tool never checks the signature, so do not trust a token because it decodes.

Prefer a browser? [DevToolss](https://devtoolss.sbs) has a JWT decoder, JSON formatter, Base64 and URL encoding, color picker, regex tester and code formatter. Free, no sign-up.

MIT licence. Made by Cipherzero.

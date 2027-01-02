# Password storage notes

- Never store plain passwords, and never store a fast hash like SHA-256 by itself.
- Use a slow, salted password hash such as bcrypt or Argon2.
- The salt is stored with the hash and makes identical passwords produce different values.
- Verification recomputes the hash and compares it through the library, not by hand.

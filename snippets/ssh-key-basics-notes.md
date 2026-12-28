# SSH key basics, notes

- Generate a key pair with ssh-keygen, keep the private key on your machine only.
- Add the public key (.pub) to the server or service, never the private one.
- Use a passphrase on the private key and an agent to avoid retyping it.
- File permissions matter: private key 600, .ssh folder 700, or ssh refuses to use them.

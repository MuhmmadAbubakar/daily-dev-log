# Linux file permissions

Each file has three groups: owner, group and others.
Each group can have read (4), write (2) and execute (1).

- 755: owner can do everything, others can read and run
- 644: owner can read and write, others can only read
- 600: only the owner can read and write, good for private files

Quick check before sharing a file: who really needs write access? Usually fewer people than the default.

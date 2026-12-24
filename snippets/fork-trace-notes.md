# Tracing fork()

- fork() returns 0 in the child and the child PID in the parent.
- Code after fork() runs in both processes unless guarded.
- Each extra fork() can double the process count, so count carefully.
- wait() lets a parent collect a child's exit status and avoid zombies.
- A zombie has finished but its parent has not collected its status yet.

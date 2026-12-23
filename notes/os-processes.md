# Operating system process notes

- Orphan process: parent ends before the child, so init adopts the child.
- Zombie process: child has finished but the parent has not read its exit status yet, so an entry stays in the process table.
- IPC: ways processes exchange data, such as pipes, shared memory and message queues.
- Pipe: a one way channel. One process writes, another reads, in order.

One line memory trick: orphan lost its parent, zombie finished but was not collected.

# IPC and pipes

- IPC is how processes exchange data and coordinate.
- A pipe is a one-way channel: one end writes, the other reads.
- Anonymous pipes suit related processes, often parent and child.
- Named pipes (FIFOs) have a filesystem path, so unrelated processes can use them.
- Close unused pipe ends, or readers may wait forever for EOF.

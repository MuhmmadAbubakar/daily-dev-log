# tmux basics

Notes from a TryHackMe room on tmux, a terminal multiplexer.
It keeps sessions alive on a server even after you disconnect.

- `tmux new -s work` start a named session
- `Ctrl+b` then `d` detach, session keeps running
- `tmux attach -t work` reattach later
- `tmux ls` list sessions
- `Ctrl+b` then `%` split pane vertically, `"` splits horizontally
- `Ctrl+b` then arrow keys move between panes
- `Ctrl+b` then `c` new window, `n` and `p` switch windows

Useful when a long task runs over SSH and the connection might drop.

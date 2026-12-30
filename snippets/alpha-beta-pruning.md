# Alpha-beta pruning

Minimax explores every move. Alpha-beta keeps two bounds:

- alpha: best score the maximizer can already guarantee
- beta: best score the minimizer can already guarantee

When alpha >= beta, the branch cannot change the final choice, so prune it.

Same result as minimax, far fewer nodes visited when moves are ordered well.

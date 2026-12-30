# NumPy broadcasting

Broadcasting lets arrays of different shapes work together without copying data.

Rules, comparing shapes from the right:

1. Dimensions are compatible if they are equal, or one of them is 1.
2. Missing leading dimensions are treated as 1.
3. A dimension of 1 stretches to match the other.

Example: shape (3, 1) with shape (1, 4) gives (3, 4). Shape (3,) with shape (4,) fails, because 3 and 4 differ and neither is 1.

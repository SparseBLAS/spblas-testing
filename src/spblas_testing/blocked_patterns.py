from operator import index
from typing import Literal

import numpy as np

from .simplicial_patterns import singleton_pattern


BlockPosition = Literal["upper_left", "upper_right", "lower_left", "lower_right", "center"]


def dense_block_pattern(
    nrows: int, ncols: int, row: int, col: int, height: int, width: int
) -> np.ndarray:
    """Occupy [row, row + height) × [col, col + width) in a Boolean matrix."""
    nrows, ncols, row, col, height, width = map(
        index, (nrows, ncols, row, col, height, width)
    )
    if nrows < 1 or ncols < 1 or height < 1 or width < 1:
        raise ValueError("Matrix and block dimensions must be positive.")
    if not (0 <= row <= nrows - height and 0 <= col <= ncols - width):
        raise ValueError("Block must lie entirely within the matrix.")

    pattern = np.zeros((nrows, ncols), dtype=bool)
    pattern[row : row + height, col : col + width] = True
    return pattern


def positioned_block_pattern(
    N: int, b: int, position: BlockPosition = "center"
) -> np.ndarray:
    """Place a b × b block in an N × N matrix.

    Each axis uses intervals of length b starting at 0, (N - b) // 2,
    and N - b. The two edge intervals are disjoint.
    """
    N, b = index(N), index(b)
    if not 1 <= b <= N // 2:
        raise ValueError("Require 1 <= b <= N // 2.")

    high = N - b
    middle = high // 2
    starts = {
        "upper_left": (0, 0),
        "upper_right": (0, high),
        "lower_left": (high, 0),
        "lower_right": (high, high),
        "center": (middle, middle),
    }
    if position not in starts:
        raise ValueError(f"Unknown block position: {position!r}.")
    row, col = starts[position]
    return dense_block_pattern(N, N, row, col, b, b)


def dense_pattern(N: int) -> np.ndarray:
    """Generate a dense pattern. All entries are non-zero in a square matrix of shape (N,N).

    Parameters
    ----------
    N : int
        Matrix order (square matrix of shape (N,N))
    """

    assert N >= 1, "N must be greater than or equal to 1 to generate a dense pattern."

    A = np.ones((N, N), dtype=bool)

    return A


def blocked_singleton_pattern(
    N: int,
    b: int,
    quadrant: BlockPosition = "center",
) -> np.ndarray:
    """Generate a blocked singleton sparse pattern. A single dense block of size (b,b) present in a square matrix of shape (N*b,N*b).

    Parameters
    ----------
    N : int
        Matrix block-order (square matrix of shape (N*b,N*b))
    b : int
        Block size (dense block of shape (b,b))
    quadrant : BlockPosition, optional
        Quadrant in which the dense block is located. The default is "center".
    """

    return np.kron(singleton_pattern(N, quadrant), dense_pattern(b))


if __name__ == "__main__":
    import matplotlib.pyplot as plt

    Ns = [3, 4, 5]

    bs = [2, 3]

    quadrants = ["upper_left", "upper_right", "lower_left", "lower_right", "center"]

    for N in Ns:
        for b in bs:
            for quadrant in quadrants:
                try:
                    A = blocked_singleton_pattern(N, b, quadrant)
                    plt.imshow(A, cmap="gray")
                    plt.title(
                        f"Blocked Singleton Pattern (N={N}, b={b}, quadrant={quadrant})"
                    )
                    plt.show()
                except ValueError as e:
                    print(f"Skipping N={N}, b={b}, Quadrant={quadrant}: {e}")

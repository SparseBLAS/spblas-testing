import numpy as np

from typing import Literal

from simplicial_patterns import singleton_pattern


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
    quadrant: Literal[
        "upper_left",
        "upper_right",
        "lower_left",
        "lower_right",
        "center",
    ] = "center",
) -> np.ndarray:
    """Generate a blocked singleton sparse pattern. A single dense block of size (b,b) present in a square matrix of shape (N*b,N*b).

    Parameters
    ----------
    N : int
        Matrix block-order (square matrix of shape (N*b,N*b))
    b : int
        Block size (dense block of shape (b,b))
    quadrant : Literal[ &quot;upper_left&quot;, &quot;upper_right&quot;, &quot;lower_left&quot;, &quot;lower_right&quot;, &quot;center&quot;, ], optional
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

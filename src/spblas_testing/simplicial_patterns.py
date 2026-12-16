import numpy as np

from typing import Literal


def singleton_pattern(
    N: int,
    quadrant: Literal[
        "upper_left",
        "upper_right",
        "lower_left",
        "lower_right",
        "center",
    ] = "center",
) -> np.ndarray:
    """General a singleton sparse pattern. A single non-zero entry present in a square matrix of shape (N,N).

    Parameters
    ----------
    N : int
        Matrix order (square matrix of shape (N,N))
    quadrant : Literal[ &quot;upper_left&quot;, &quot;upper_right&quot;, &quot;lower_left&quot;, &quot;lower_right&quot;, &quot;center&quot;, ], optional
        Quadrant in which the non-zero entry is located. The default is "center".
    """

    assert N >= 3, "N must be greater than 3 to generate a singleton pattern."

    A = np.zeros((N, N), dtype=bool)

    if quadrant == "center":
        if N % 2 != 1:
            raise ValueError(
                "N must be odd to generate a singleton pattern in the center."
            )
        A[N // 2, N // 2] = True
    else:
        middle_half_quadrant = N // 4
        if quadrant == "upper_left":
            A[middle_half_quadrant, middle_half_quadrant] = True
        elif quadrant == "upper_right":
            A[middle_half_quadrant, N - middle_half_quadrant - 1] = True
        elif quadrant == "lower_left":
            A[N - middle_half_quadrant - 1, middle_half_quadrant] = True
        elif quadrant == "lower_right":
            A[N - middle_half_quadrant - 1, N - middle_half_quadrant - 1] = True
        else:
            raise ValueError(
                f"Invalid quadrant value: {quadrant}. Must be one of 'upper_left', 'upper_right', 'lower_left', 'lower_right', or 'center'."
            )

    return A


def full_row_pattern(
    N: int,
    r: int,
) -> np.ndarray:
    """Generate a full row pattern. A single full row of size (1,N) present in a square matrix of shape (N,N) at row index r.

    Parameters
    ----------
    N : int
        Matrix order (square matrix of shape (N,N))
    r : int
        Row index where the full row is located. Must be in the range [0, N-1].
    """

    assert (
        N >= 1
    ), "N must be greater than or equal to 1 to generate a full row pattern."
    assert 0 <= r < N, "Row index r must be in the range [0, N-1]."

    A = np.zeros((N, N), dtype=bool)
    A[r, :] = True

    return A


def full_column_pattern(
    N: int,
    c: int,
) -> np.ndarray:
    """Generate a full column pattern. A single full column of size (N,1) present in a square matrix of shape (N,N) at column index c.

    Parameters
    ----------
    N : int
        Matrix order (square matrix of shape (N,N))
    c : int
        Column index where the full column is located. Must be in the range [0, N-1].
    """

    assert (
        N >= 1
    ), "N must be greater than or equal to 1 to generate a full column pattern."
    assert 0 <= c < N, "Column index c must be in the range [0, N-1]."

    A = np.zeros((N, N), dtype=bool)
    A[:, c] = True

    return A


if __name__ == "__main__":
    import matplotlib.pyplot as plt

    Ns = [3, 4, 5]

    quadrants = ["upper_left", "upper_right", "lower_left", "lower_right", "center"]

    for N in Ns:
        for quadrant in quadrants:
            try:
                A = singleton_pattern(N, quadrant)
                plt.imshow(A)
                plt.title(f"Singleton Pattern (N={N}, Quadrant={quadrant})")
                plt.axis("off")
                plt.show()
            except ValueError as e:
                print(f"Skipping N={N}, Quadrant={quadrant}: {e}")

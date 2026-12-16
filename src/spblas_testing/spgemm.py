import numpy as np

import matplotlib.pyplot as plt

from simplicial_patterns import full_row_pattern, full_column_pattern
from blocked_patterns import blocked_singleton_pattern


def spgemm_explore_case(
    A: np.ndarray,
    B: np.ndarray,
):
    C = A @ B

    AiB = np.logical_and(A, B)
    AuB = np.logical_or(A, B)
    C_i_AuB = np.logical_and(C, AuB)
    C_i_AiB = np.logical_and(C, AiB)
    C_u_AuB = np.logical_or(C, AuB)
    C_u_AiB = np.logical_or(C, AiB)

    case = {
        "A": A,
        "B": B,
        "C": C,
        "AiB": AiB,
        "AuB": AuB,
        "C_i_AuB": C_i_AuB,
        "C_i_AiB": C_i_AiB,
        "C_u_AuB": C_u_AuB,
        "C_u_AiB": C_u_AiB,
    }

    return case


def plot_case(case: dict):
    fig, axes = plt.subplots(2, 5, figsize=(15, 6))

    for i, (key, value) in enumerate(case.items()):
        ax = axes[i // 5, i % 5]
        ax.imshow(value)
        ax.set_title(key)
        ax.axis("off")

    plt.tight_layout()
    plt.show()


if __name__ == "__main__":

    # 1. full first col times full first row
    N = 5

    case = spgemm_explore_case(
        full_column_pattern(N, 0),
        full_row_pattern(N, 0),
    )

    plot_case(case)

    # 2. full last row times full last col
    case = spgemm_explore_case(
        full_row_pattern(N, N - 1),
        full_column_pattern(N, N - 1),
    )
    plot_case(case)

    # 3. (blocked) lower left quadrant times upper right quadrant
    N = 3
    b = 3

    case = spgemm_explore_case(
        blocked_singleton_pattern(N, b, "lower_left"),
        blocked_singleton_pattern(N, b, "upper_right"),
    )
    plot_case(case)

    # 4. (blocked) lower left quandrant times center quadrant
    case = spgemm_explore_case(
        blocked_singleton_pattern(N, b, "lower_left"),
        blocked_singleton_pattern(N, b, "center"),
    )
    plot_case(case)

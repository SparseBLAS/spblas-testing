"""Symbolic SpGEMM experiments on pairs of patterns in a common index space."""

import argparse
from pathlib import Path
import sys

import numpy as np

from .blocked_patterns import block_axis_starts, positioned_block_pattern


# Bit masks encode exact membership, not inclusive intersections.
REGIONS = {1: "A", 2: "B", 3: "AB", 4: "C", 5: "AC", 6: "BC", 7: "ABC"}
CONFIGURATIONS = (
    ("identical", "Identical", "center", "center"),
    ("disjoint-empty", "Disjoint with empty product", "lower_left", "lower_right"),
    ("disjoint-nonempty", "Disjoint with nonempty product", "lower_left", "upper_right"),
    ("partial-overlap", "Partial overlap", "lower_left", "center"),
)


def spgemm_explore_case(A: np.ndarray, B: np.ndarray) -> dict:
    """Compute C, contribution counts W, and support comparisons for square Boolean inputs.

    Region names list all sets containing a coordinate: e.g. AB counts
    coordinates shared by A and B but not C. The all-absent region is omitted.
    """
    if A.ndim != 2 or A.shape[0] != A.shape[1] or B.shape != A.shape:
        raise ValueError("A and B must be square matrices of the same shape.")
    if A.dtype != bool or B.dtype != bool:
        raise TypeError("A and B must have Boolean dtype.")

    W = A.astype(np.int64) @ B.astype(np.int64)
    C = W > 0
    membership = A.astype(np.uint8) + np.uint8(2) * B + np.uint8(4) * C
    counts = np.bincount(membership.ravel(), minlength=8)
    AiB = A & B
    AuB = A | B
    return {
        "A": A,
        "B": B,
        "C": C,
        "W": W,
        "regions": {name: int(counts[mask]) for mask, name in REGIONS.items()},
        "AiB": AiB,
        "AuB": AuB,
        "C_i_AuB": C & AuB,
        "C_i_AiB": C & AiB,
        "C_u_AuB": C | AuB,
        "C_u_AiB": C | AiB,
    }


def block_experiments(N: int = 16, b: int = 6):
    """Yield (slug, title, case, note) for each block pair at the requested size.

    When the last pair cannot realize partial overlap, keep the pair and
    describe the actual relation. With odd N-b, the center can intersect L
    but not H, so disjoint operands need not imply an empty product.
    """
    for slug, title, a_position, b_position in CONFIGURATIONS:
        A = positioned_block_pattern(N, b, a_position)
        B = positioned_block_pattern(N, b, b_position)
        case = spgemm_explore_case(A, B)
        note = None
        if slug == "partial-overlap" and not case["AiB"].any():
            product = "nonempty" if case["C"].any() else "empty"
            note = f"Partial overlap not realized: A and B are disjoint ({product} product)."
        yield slug, title, case, note


def _plot_regions(ax, regions, colors):
    from matplotlib.patches import Circle

    circles = {"A": (-0.55, 0.32), "B": (0.55, 0.32), "C": (0, -0.59)}
    labels = {
        "A": (-1.05, 0.45),
        "B": (1.05, 0.45),
        "C": (0, -1.22),
        "AB": (0, 0.87),
        "AC": (-0.62, -0.47),
        "BC": (0.62, -0.47),
        "ABC": (0, 0.04),
    }
    for name, (x, y) in circles.items():
        ax.add_patch(Circle((x, y), 1, color=colors[name], alpha=0.17))
        ax.add_patch(Circle((x, y), 1, fill=False, edgecolor=colors[name], lw=1.5))
        ax.text(
            x * 2, 1.23 if name != "C" else -1.75, name,
            color=colors[name], ha="center", va="center", weight="bold",
        )
    for name, (x, y) in labels.items():
        ax.text(x, y, str(regions[name]), ha="center", va="center")
    ax.set(
        xlim=(-1.65, 1.65), ylim=(-1.88, 1.37), aspect="equal",
        title="Occupied coordinates (schematic)",
    )
    ax.set_axis_off()


def plot_case(
    case: dict,
    title: str = "Symbolic SpGEMM",
    *,
    multiplicity_limit: int = 0,
    block_size: int | None = None,
):
    """Return a five-panel figure with optional block guides and a shared color limit."""
    import matplotlib.pyplot as plt
    from matplotlib.colors import BoundaryNorm, LinearSegmentedColormap, ListedColormap
    from matplotlib.ticker import MaxNLocator

    colors = {"A": "#2166ac", "B": "#b44907", "C": "#21744b"}
    fig, axes = plt.subplot_mosaic(
        "AABBCC\nVVVWWW", figsize=(9, 6.5), layout="constrained"
    )
    fig.suptitle(title)
    for name, color in colors.items():
        ax = axes[name]
        ax.spy(case[name], cmap=ListedColormap(["white", color]))
        ax.set_title(name, color=color, fontweight="bold")
        ax.tick_params(top=False, labeltop=False, bottom=True, labelbottom=True)
        ax.xaxis.set_major_locator(MaxNLocator(nbins=4, integer=True))
        ax.yaxis.set_major_locator(MaxNLocator(nbins=4, integer=True))

    _plot_regions(axes["V"], case["regions"], colors)
    W = case["W"]
    maximum = max(multiplicity_limit, int(W.max(initial=0)))
    ax = axes["W"]
    if maximum == 0:
        cmap = ListedColormap(["white"])
    else:
        cmap = LinearSegmentedColormap.from_list(
            "multiplicity", ["white", colors["C"]], N=maximum + 1
        )
    norm = BoundaryNorm(np.arange(maximum + 2) - 0.5, cmap.N)
    image = ax.imshow(W, interpolation="nearest", norm=norm, cmap=cmap)
    ticks = range(maximum + 1) if maximum <= 8 else MaxNLocator(nbins=6, integer=True)
    fig.colorbar(image, ax=ax, ticks=ticks, label="Contributions per coordinate")
    ax.set_title(f"Multiplicity W (total: {W.sum()})")
    ax.xaxis.set_major_locator(MaxNLocator(nbins=4, integer=True))
    ax.yaxis.set_major_locator(MaxNLocator(nbins=4, integer=True))

    if block_size is not None:
        N = W.shape[0]
        edges = {
            edge
            for start in block_axis_starts(N, block_size)
            for edge in (start, start + block_size)
            if 0 < edge < N
        }
        style = dict(color="0.52", linewidth=0.7, alpha=0.75, linestyle=(0, (3, 3)))
        for name in ("A", "B", "C", "W"):
            for edge in sorted(edges):
                # Integer indices are cell centers; place each guide between cells.
                axes[name].axvline(edge - 0.5, **style)
                axes[name].axhline(edge - 0.5, **style)
    return fig


def main() -> None:
    parser = argparse.ArgumentParser(description="Visualize four symbolic block SpGEMM products.")
    parser.add_argument("--size", type=int, default=16, metavar="N", help="matrix order (default: 16)")
    parser.add_argument("--block-size", type=int, default=6, metavar="B", help="block order (default: 6)")
    parser.add_argument(
        "--output-dir", type=Path,
        help="write SVG and PNG figures here (default without --show: spgemm-figures)",
    )
    parser.add_argument("--show", action="store_true", help="display figures interactively")
    args = parser.parse_args()
    if not 1 <= args.block_size <= args.size // 2:
        parser.error("require 1 <= B <= N // 2")
    if args.output_dir is None and not args.show:
        args.output_dir = Path("spgemm-figures")

    import matplotlib

    if not args.show:
        matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    if args.output_dir is not None:
        args.output_dir.mkdir(parents=True, exist_ok=True)

    for slug, title, case, note in block_experiments(args.size, args.block_size):
        title = f"{title} · N={args.size}, b={args.block_size}"
        if note is not None:
            print(f"N={args.size}, b={args.block_size}: {note}", file=sys.stderr)
            title += f"\n{note}"
        fig = plot_case(
            case, title, multiplicity_limit=args.block_size, block_size=args.block_size
        )
        if args.output_dir is not None:
            stem = args.output_dir / f"{slug}-N{args.size}-b{args.block_size}"
            fig.savefig(stem.with_suffix(".svg"))
            fig.savefig(stem.with_suffix(".png"), dpi=200)
        if not args.show:
            plt.close(fig)
    if args.show:
        plt.show()


if __name__ == "__main__":
    main()

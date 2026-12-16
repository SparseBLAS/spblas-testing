import unittest

import numpy as np

from spblas_testing.blocked_patterns import (
    blocked_singleton_pattern,
    dense_block_pattern,
    positioned_block_pattern,
)
from spblas_testing.simplicial_patterns import full_column_pattern, full_row_pattern
from spblas_testing.spgemm import block_experiments, plot_case, spgemm_explore_case


class BlockPatternsTest(unittest.TestCase):
    def test_rectangular_block_at_boundary(self):
        pattern = dense_block_pattern(4, 5, 2, 2, 2, 3)
        self.assertEqual(pattern.shape, (4, 5))
        self.assertEqual(pattern.dtype, np.dtype(bool))
        self.assertEqual(
            set(zip(*pattern.nonzero())), {(i, j) for i in (2, 3) for j in (2, 3, 4)}
        )

    def test_invalid_blocks(self):
        for args in [(0, 5, 0, 0, 1, 1), (4, 5, 0, 0, 0, 1), (4, 5, -1, 0, 2, 3),
                     (4, 5, 3, 0, 2, 3), (4, 5, 0, 3, 2, 3)]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                dense_block_pattern(*args)
        for N, b in [(1, 1), (16, 0), (16, 9)]:
            with self.subTest(N=N, b=b), self.assertRaises(ValueError):
                positioned_block_pattern(N, b)
        with self.assertRaises(ValueError):
            positioned_block_pattern(16, 6, "unknown")

    def test_five_positions_and_three_way_partition(self):
        for name, row, col in [
            ("upper_left", 0, 0), ("upper_right", 0, 6), ("lower_left", 6, 0),
            ("lower_right", 6, 6), ("center", 3, 3),
        ]:
            with self.subTest(position=name):
                pattern = positioned_block_pattern(9, 3, name)
                self.assertEqual(
                    set(zip(*pattern.nonzero())),
                    {(i, j) for i in range(row, row + 3) for j in range(col, col + 3)},
                )


class SymbolicProductTest(unittest.TestCase):
    def assert_product(self, case, expected_W):
        self.assertEqual(case["C"].dtype, np.dtype(bool))
        self.assertTrue(np.issubdtype(case["W"].dtype, np.integer))
        np.testing.assert_array_equal(case["W"], expected_W)
        np.testing.assert_array_equal(case["C"], expected_W > 0)

    def test_default_configurations(self):
        expected = {
            "identical": (slice(5, 11), slice(5, 11), 6, {"ABC": 36}),
            "disjoint-empty": (slice(0), slice(0), 0, {"A": 36, "B": 36}),
            "disjoint-nonempty": (slice(10, 16), slice(10, 16), 6,
                                  {"A": 36, "B": 36, "C": 36}),
            "partial-overlap": (slice(10, 16), slice(5, 11), 1,
                                {"A": 30, "B": 30, "C": 25, "AC": 5, "BC": 5, "ABC": 1}),
        }
        cases = {slug: (case, note) for slug, _, case, note in block_experiments()}
        self.assertEqual(cases.keys(), expected.keys())
        for slug, (rows, cols, multiplicity, regions) in expected.items():
            with self.subTest(configuration=slug):
                case, note = cases[slug]
                self.assertIsNone(note)
                self.assertEqual((case["A"].sum(), case["B"].sum()), (36, 36))
                W = np.zeros((16, 16), dtype=int)
                W[rows, cols] = multiplicity
                self.assert_product(case, W)
                self.assertEqual(case["regions"], dict.fromkeys(
                    ("A", "B", "C", "AB", "AC", "BC", "ABC"), 0
                ) | regions)

        partial, _ = cases["partial-overlap"]
        self.assertEqual(partial["C"].sum(), 36)
        self.assertEqual(partial["AiB"].sum(), 1)
        self.assertEqual(partial["W"].sum(), 36)

    def test_overlap_at_other_sizes(self):
        for N, b, start, shared, multiplicity in [
            (2, 1, 0, 0, 1),   # Smallest valid case: center coincides with upper left.
            (9, 3, 3, 0, 0),   # Exact partition; no contracted indices in common.
            (8, 3, 2, 0, 1),   # Odd offset: L overlaps M but H does not.
            (12, 6, 3, 9, 3),  # Symmetric overlap at the maximum block size.
            (10, 5, 2, 6, 3),  # Asymmetric overlap at the maximum block size.
        ]:
            with self.subTest(N=N, b=b):
                slug, _, case, note = list(block_experiments(N, b))[-1]
                self.assertEqual(slug, "partial-overlap")
                self.assertEqual(case["AiB"].sum(), shared)
                W = np.zeros((N, N), dtype=int)
                W[N - b :, start : start + b] = multiplicity
                self.assert_product(case, W)
                if shared:
                    self.assertIsNone(note)
                else:
                    self.assertIn("Partial overlap not realized", note)
                    self.assertIn("nonempty product" if multiplicity else "(empty product)", note)

    def test_original_explorations(self):
        A = blocked_singleton_pattern(3, 3, "lower_left")
        W = np.zeros((9, 9), dtype=int)
        W[6:9, 6:9] = 3
        self.assert_product(spgemm_explore_case(A, blocked_singleton_pattern(3, 3, "upper_right")), W)
        self.assert_product(spgemm_explore_case(A, blocked_singleton_pattern(3, 3)), np.zeros_like(W))

        self.assert_product(
            spgemm_explore_case(full_column_pattern(5, 0), full_row_pattern(5, 0)),
            np.ones((5, 5), dtype=int),
        )
        W = np.zeros((5, 5), dtype=int)
        W[4, 4] = 5
        self.assert_product(spgemm_explore_case(full_row_pattern(5, 4), full_column_pattern(5, 4)), W)

    def test_exclusive_ab_region_and_wide_counts(self):
        A = np.zeros((3, 3), dtype=bool)
        A[0, 1] = True
        case = spgemm_explore_case(A, A)
        self.assertEqual(case["regions"]["AB"], 1)
        self.assertEqual(case["regions"]["ABC"], 0)
        self.assertFalse(case["C"].any())

        A = np.zeros((256, 256), dtype=bool)
        A[0, :] = True
        B = np.zeros_like(A)
        B[:, 0] = True
        W = np.zeros(A.shape, dtype=int)
        W[0, 0] = 256
        self.assert_product(spgemm_explore_case(A, B), W)


class PlotCaseTest(unittest.TestCase):
    def test_guides_align_with_internal_cell_edges_in_all_matrix_panels(self):
        import matplotlib

        matplotlib.use("Agg")
        import matplotlib.pyplot as plt

        for N, b, expected in [(16, 6, [4.5, 5.5, 9.5, 10.5]), (9, 3, [2.5, 5.5])]:
            with self.subTest(N=N, b=b):
                _, _, case, _ = list(block_experiments(N, b))[-1]
                fig = plot_case(case, block_size=b)
                try:
                    matrix_axes = [ax for ax in fig.axes if ax.images]
                    self.assertEqual(len(matrix_axes), 4)
                    for ax in matrix_axes:
                        vertical, horizontal = [], []
                        for line in ax.lines:
                            self.assertTrue(line.is_dashed())
                            x0, x1 = line.get_xdata()
                            y0, y1 = line.get_ydata()
                            if x0 == x1:
                                vertical.append(x0)
                            elif y0 == y1:
                                horizontal.append(y0)
                        self.assertEqual(sorted(vertical), expected)
                        self.assertEqual(sorted(horizontal), expected)
                finally:
                    plt.close(fig)


if __name__ == "__main__":
    unittest.main()

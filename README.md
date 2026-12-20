# spblas-testing
This repository contains the ongoing discussions and implementation related to sparse blas testing.

*This repository represent a work-in-progress. Contributions are welcomes and discussions happen offline through the Github issues tracker.*

# Testing layers
We propose to separate the testing suite in 4 distinct, and composable, layers:
1. **Structural properties:** *Index spaces, occupied coordinates, pattern construction, structural relationships between operands.*
2. **Numerical properties:** *Scalar types, value assignment, explicit zeros, cancellation, conditioning and numerical range.*
3. **Storage representation:** *CSR, CSC, COO, index and offset types, sorting, index bases, capacity and duplicates where permitted.*
4. **Operation and validation:** *Operation selection, supported API variants and execution sequences, stage contracts, expected results, validation criteria, and error conditions.*

Cross-layer constraints applies, and between each layers a filter prevent incompatible, and non-representative, combinations.

  Notes:
  - I rolled back from the "hierarchical" terminology as a deeper layer can have a selection impact on a surface one. For example; when testing SpGEMM we need to know the operation (layer 4) before choosing the compatibility index space of the two structural operands (layer 1).

## Orientation
The different layers are discussed in their respective documents:
1. [Structural properties](docs/01_structural_properties.md)
2. [Numerical properties](docs/02_numerical_properties.md)
3. [Storage representation](docs/03_storage_representation.md)
4. [Operation and validation](docs/04_operation_and_validation.md)

## Types of raised errors

### Layer 1 - structural properties
- **Traversal correctness:** respect of the mathematical operations.
- **Performance culprits:** performance behaviors related to exercised patterns parameters.
### Layer 2 - numerical properties
### Layer 3 - storage representation
### Layer 4 - operation and validation


# Implementation
The library is separated in two parts. The first one is a C++ header-only library that implement the the generators, the different composable layers, as well as the validation. The second part is a Python module that generate visualizations related to the testing infrastructure and its documentation.


# Installation and DevEnv

## Install using uv

[Install uv](https://docs.astral.sh/uv/getting-started/installation/), then run from the repository root:

```sh
uv sync --locked
```

uv uses Python 3.15 (set in `.python-version`) and installs the project and its
locked dependencies into `.venv`. Use `uv run` to run commands without activating it.

## Symbolic SpGEMM figures

```sh
uv run python -m spblas_testing.spgemm --output-dir spgemm-figures
uv run python -m spblas_testing.spgemm --size 9 --block-size 3 --show
uv run python -m unittest discover -s tests
```

The first command exports SVG and PNG without a display. The default examples
(`N=16`, `b=6`) are generated in [`figures/spgemm/`](figures/spgemm/). Each run uses a
shared integer multiplicity scale from 0 to `b`. Dashed guides mark the same
block boundaries in every matrix panel. If the lower-left/center pair
does not overlap at the selected size, its figure still shows the actual
product and explains why it is not a partial-overlap example. Use `--show` with
`--output-dir` to both display and export.

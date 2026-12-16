# Framework for Structural Coverage

## Structural Properties

### Sparsity pattern

Definition:
Given $I \in \matcal{N}^{m}$ and $J \in \matcal{N}^{n}$, the sparsity pattern $\matcal{P}$ is defined as:
\[
P \ineq I \times J
\]

Equivalently we can use its boolean representation:
\[
P\in\{0,1\}^{m\times n},
\qquad
P_{ij}=\mathbf 1_{(i,j)\in\mathcal P}.
\]

We will use the following 3 fundamental structural componenets throughout the rest of this document:
- The row index space $I$
- The column index space $J$
- The set of occupied coordinates, or *pattern*, $P$

  Note: An occupied coordinate doesn't need to contain a numerical nonzero value. Explicit zeros can be represented and belong to layer 3, their coordinates belong to layer 1.

### Index space
We propose a semantic distinction between two types of sparsity patterns given their respective index spaces.

1. Distinc index space
$P \ineq U \times V$

The rows and columns index of the patterns that belong to this category does not represent the same set of entities (e.g. a rectangular selection or restriction/prolongation pattern connecting different domains).
The patterns that belong to this categorie admits a bipartie graph representation.

2. Shared index space
$P /ineq V \ times V$

The rows and columns index of the patterns that belong to this category represent the same set of entities (e.g. a tridiagonal system connecting degrees of freedom within the same domains).
The patterns that belong to this category admits, on top the a bipartite graph representation, an adjency graph representation.

#### Examples

| Pattern | Index space | Typical interpretation |
--------------------------------------------------
| Tridiagonal | Shared | Local coupling within a domain |
| Arrowhead | Shared | Global coupling through a hub |
| Diagonal | Shared | Independent degrees of freedom |
| Permutation | Distinc | Bijective index mapping |
| Rectangular selection | Distinc | Selection or embedding between index spaces|
| Restriction/Prolongation | Distinc | Mapping between discretization levels |


### Multidimensional taxonomy
Each patterns can be categorized alongside the following proposed axis, with associated properties:

Axis	| Example properties
Dimensions	| Square, tall, wide, zero extent
Diagonal structure |	Complete, partial, absent
Structural symmetry |	Symmetric, asymmetric
Triangularity |	Lower, upper, diagonal, neither
Connectivity |	Connected, disconnected, isolated vertices
Degree distribution |	Uniform, skewed, empty rows or columns, dense rows or columns
Geometric structure |	Banded, arrowhead, stencil, checkerboard
Mapping properties |	Permutation, injection, selection, many-to-one
Granularity |	Entrywise, uniformly blocked, heterogeneously blocked
Index ordering |	Natural, reversed, permuted, interleaved


### Operation compatibility
Operation compatibility with the prescribed pattern is a function of different constraints which depends on the specific operation.
They can be structurals (e.g. SpTRSV needs a square matrix and a given effective upper or lower triangular pattern, SpGEMM needs compatibility in the contracted $A$ and $B$ dimmensions) or numerical (e.g. SpTRSV needs no zeros on the diagonal).

Besides operation compatibility we propose the following 3 categories when selecting combinations:
1. **Incompatibles:** cannot form a valid instance of the operation.
2. **Valid but redundant:** admissible but adds little new structural coverage.
3. **Structurally interesting:** exercises a specific property or interaction that expand the structural coverage.


## Patterns definitions

### Entri-wise patterns
TODO:
- definition of an entrywise pattern
- listing of such patterns? (here would be nice to have a table, with the different properties and also adjacency and bipartite graph as well as spy plots automatically taken and generated from the generators in the structural layer.)

### Blocked-patterns
Blocked pattern consists in blocked extensions of the entri-wise patterns.
Each entry of an entry-wise pattern is expanded into a densely connected componenent.
Edges initialy connecting individual entries now connect full expanded blocks.



#### Uniform block expansion
Given a Boolean pattern $S$ and an elementary block pattern $H$:

\[
P=S\otimes H.
\]

If \(S\in\{0,1\}^{p\times q}\) and \(H\in\{0,1\}^{r\times s}\), then
\[
P\in\{0,1\}^{pr\times qs}.
\]

TODO: 
- Add a visual example of an entrywise pattern and a block and the expansion, e.g. tridiagonal and a block -> block tridiagonal. Would be good to have that also taken from a generation in the structural layer generators.



#### Heterogeneous blocks
TODO:
- Develop and formalize the idea better

To support variable block sizes, we introduce a partition-based generalization of the presented block expansion.

Partition the row and column spaces:
\[
I=I_1\sqcup\cdots\sqcup I_p,
\qquad
J=J_1\sqcup\cdots\sqcup J_q.
\]

Let \(S\) be a coarse Boolean pattern. For each occupied coarse coordinate \((u,v)\), associate a local pattern
\[
\mathcal H_{uv}\subseteq I_u\times J_v.
\]

The complete pattern is then
\[
\boxed{
\mathcal P=\bigcup_{(u,v)\in\mathcal S}\mathcal H_{uv}
}
\]

This construction permits:
- Different row and column block sizes.
- Rectangular blocks.
- Different internal sparsity within blocks.
- Dense, diagonal, triangular or irregular local patterns.
- Nested or hierarchical block structures.

TODO:
- What about dense rectangualr sub-blocks to investigate pattenr interaction?
- A cartesian product generator?
- Needs to avoid redundance in the generators capabilities.

## Pattern interactions as principal testing dimension

Describe:
- disjoint
- identical
- partial overlap
- strict inclusion

### Contribution multiplicity
In order to exercice different accumulation behaviors, we introduce the concept of contribution multiplicity.

For every potetnial output coordinates $i,j$ we can associate a contribution count:
\[
W_{ij}=\sum_{k\in K} P_{A,ik}P_{B,kj},
\]

Furthermore we can study the following metrics:
\[
w_{\max}=\max_{i,j}W_{ij},
\qquad
F=\sum_{i,j} W_{ij}.
\]
with $F$ the total number of candidate scalar product contributions.

$F$ can also be expressed in terms of columns and rows degrees:
\[
F=\sum_{k\in K}
d_A^{\mathrm{col}}(k)\,
d_B^{\mathrm{row}}(k).
\]

### Dense block positions
Let
\[
\mathcal P_A=R_A\times K_A,
\qquad
\mathcal P_B=K_B\times Q_B.
\]

Here A and B each contain a single dense rectangular sub-block. Their symbolic product satisfies
\[
\boxed{
\mathcal P_C=
\begin{cases}
\varnothing & K_A\cap K_B=\varnothing,\\
R_A\times Q_B & K_A\cap K_B\ne\varnothing.
\end{cases}
}
\]

Furthermore, every occupied output coordinate receives exactly
\[
W_{ij}=|K_A\cap K_B|
\]

structural contributions.

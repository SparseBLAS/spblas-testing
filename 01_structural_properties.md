# Layer 1 - Structural properties
The first layer of the testing suite aims to exercise traversal correctness of the operand's and results patterns as well as performances culprits related to patterns properties.

Structural covering is achieved through 2 separated generators:
- **quasi-exhaustive patterns generator:** create all possible patterns combinations with sizes: $(1*1)$, $(2*1)$, $(2*1)^T$, $(2*2)$, $(3*1)$, $(3*1)^T$, $(3*2)$, $(3*2)^T$, $(3*3)$. Remove duplicated structural pairs (hence *quasi-*).
- **scallable realistic presets:** a set of realistic pattern generators curated from typical sparse matrices arising from scientific computing. These patterns are generated through presets of *patterns parameter* of the *generic patterns generators*.

The quasi-exhaustive patterns generator aims to exercise strict indexing correctness through all possible pattern cases (and their combinations).
These test cases are non-scallable and do not exercise performance related issues that can arise from certain structural properties of large sparse matrices (e.g. large degree imbalance, dense local cluster).

To exercice implementation 



Generic patterns generators:

Patterns parameters:

Patterns properties:

# Definitions
**Sparsity pattern $\mathcal{P}$**
Given $I \in \mathbb{Z}^{+^{m}}$ and $J \in \mathbb{Z}^{+^{m}}$, the sparsity pattern $\mathcal{P}$ is defined as:
$$
P \subseteq I \times J
$$

We also define its boolean representation:
$$
P\in\{0,1\}^{m\times n},
\qquad
P_{ij}=\mathbf 1_{(i,j)\in\mathcal P}.
$$
Throughout the rest of this document, we will refer to $I$, $J$, and $\mathcal{P}$ as:
- The row index space: $I$
- The column index space $J$
- The set of occupied coordinates, or *sparsity pattern*: $\mathcal{P}$

**Structural non-zeros**
A structural non-zero is represented by a non-zero index pair $(i,j)$ in $\mathcal{P}$.

Notes: 
  - A structural non-zeros doesn't need to contain a numericaly nonzero value. Explicit zeros can be exercised and belong to layer 2, their coordinates belong to layer 1.



# Generators

## quasi-exhaustive patterns generator

| Parameters                          | Description                                  |
| ----------------------------------- | -------------------------------------------- |
| $N$                                 | Number of rows in $A$                        |
| $M$                                 | Number of cols in $A$ (resp. rows in $B$)     |
| $K$                                 | Number of cols in $B$                        |
| $N_{elem}^{A}=N*M$                   | Number of elements in $A$                   |
| $N_{elem}^{B}=M*K$                   | Number of elements in $B$                   |
| $N_{comb}^{A}=2^{N_{elem}^{A}}$       | Number of possible sparsity patterns in $A$ |
| $N_{comb}^{B}=2^{N_{elem}^{B}}$       | Number of possible sparsity patterns in $B$ |
| $N_{comb}=N_{comb}^{A}*N_{comb}^{B}$  | Number of joint sparsity pattern combinations |

#### BLAS1

| $x$     | $y$     | $N_{comb}^{x}$ | $N_{comb}$ |
| ------- | ------- | -------------- | ---------- |
| $(1*1)$ | $(1*1)$ | $2^1=2$        | $2^2=4$    |
| $(2*1)$ | $(2*1)$ | $2^2=4$        | $2^4=16$   |
| $(3*1)$ | $(3*1)$ | $2^3=8$        | $2^6=64$   |

$$
N_{comb}^{total} = 4+16+64 = 84
$$

#### BLAS2

| $A$     | $x$     | $N_{comb}^{A}$ | $N_{comb}$  |
| ------- | ------- | -------------- | ----------- |
| $(1*1)$ | $(1*1)$ | $2^1=2$        | $2^2=4$     |
| $(1*2)$ | $(2*1)$ | $2^2=4$        | $2^4=16$    |
| $(1*3)$ | $(3*1)$ | $2^3=8$        | $2^6=64$    |
| $(2*1)$ | $(1*1)$ | $2^2=4$        | $2^3=8$     |
| $(2*2)$ | $(2*1)$ | $2^4=16$       | $2^6=64$    |
| $(2*3)$ | $(3*1)$ | $2^6=64$       | $2^9=512$   |
| $(3*1)$ | $(1*1)$ | $2^3=8$        | $2^4=16$    |
| $(3*2)$ | $(2*1)$ | $2^6=64$       | $2^8=256$   |
| $(3*3)$ | $(3*1)$ | $2^9=512$      | $2^{12}=4096$ |

Considering only the sparsity patterns of $A$:
$$
N_{comb}^{A,total}
= 2+4+8+4+16+64+8+64+512
= 682
$$

Considering the joint sparsity patterns of $A$ and $x$:
$$
N_{comb}^{total}
= 4+16+64+8+64+512+16+256+4096
= 5036
$$

#### BLAS3

| $A$     | $B$     | $N_{comb}$       |
| ------- | ------- | ---------------- |
| $(1*1)$ | $(1*1)$ | $2^2=4$          |
|         | $(1*2)$ | $2^3=8$          |
|         | $(1*3)$ | $2^4=16$         |
| $(1*2)$ | $(2*1)$ | $2^4=16$         |
|         | $(2*2)$ | $2^6=64$         |
|         | $(2*3)$ | $2^8=256$        |
| $(1*3)$ | $(3*1)$ | $2^6=64$         |
|         | $(3*2)$ | $2^9=512$        |
|         | $(3*3)$ | $2^{12}=4096$    |
| $(2*1)$ | $(1*1)$ | $2^3=8$          |
|         | $(1*2)$ | $2^4=16$         |
|         | $(1*3)$ | $2^5=32$         |
| $(2*2)$ | $(2*1)$ | $2^6=64$         |
|         | $(2*2)$ | $2^8=256$        |
|         | $(2*3)$ | $2^{10}=1024$    |
| $(2*3)$ | $(3*1)$ | $2^9=512$        |
|         | $(3*2)$ | $2^{12}=4096$    |
|         | $(3*3)$ | $2^{15}=32768$   |
| $(3*1)$ | $(1*1)$ | $2^4=16$         |
|         | $(1*2)$ | $2^5=32$         |
|         | $(1*3)$ | $2^6=64$         |
| $(3*2)$ | $(2*1)$ | $2^8=256$        |
|         | $(2*2)$ | $2^{10}=1024$    |
|         | $(2*3)$ | $2^{12}=4096$    |
| $(3*3)$ | $(3*1)$ | $2^{12}=4096$    |
|         | $(3*2)$ | $2^{15}=32768$   |
|         | $(3*3)$ | $2^{18}=262144$  |
$$
N_{comb}^{total}
= \sum_{N=1}^{3}\sum_{M=1}^{3}\sum_{K=1}^{3}
2^{NM+MK}
= 348308
$$
#### Generalization to dimension $D$
| Level | Shape combinations | Sparsity pattern combinations              |
| ----- | ------------------ | ------------------------------------------ |
| BLAS1 | \(D\)              | $\displaystyle\sum_{M=1}^{D}2^{2M}$        |
| BLAS2 | \(D^2\)            | $\displaystyle\sum_{N,M=1}^{D}2^{NM+M}$    |
| BLAS3 | \(D^3\)            | $\displaystyle\sum_{N,M,K=1}^{D}2^{NM+MK}$ |


## scallable realistic presets
In this section we first present the different patterns parameter that ...

We present in this subsection a catalogue of realistic sparse matrices in the form of...


TODO:
- synthetic generators
- 2D,3D fem-types generators


The following table present an initial taxonomy of the structural patterns:

| Axes                    | Roles in the taxonomy                                                          |
| ----------------------- | ------------------------------------------------------------------------------ |
| Index space             | Distinguish shared and distinct domains                                        |
| Representative patterns | Sparsity patterns representative of typical SpBLAS applications and exercising |

Each case derived from a combination of the characterized structural patterns present differents structural properties. Some of these properties are presented in the following table:




## Index space
We propose a semantic distinction between sparsity patterns given their respective index spaces.

**Distinct index space $\mathcal{P} \subseteq U \times V$:**
Under a distinct index space, the rows and columns of the pattern do not represent the same set of entities.
The patterns that belong to this category admits a bipartie graph representation.

Examples:
- Restriction/prolongation patterns representing mappings between discretization levels
- Rectangular selection (or embedding) patterns

**Shared index space $\mathcal{P} \subseteq V \times V$:**
Under a shared index space, the rows and columns of the pattern represent the same set of entities.
The patterns that belong to this category admits, on top of a bipartite graph, an adjency graph representation.

Examples:
- A tridiagonal system connecting degrees of freedom within the same domain
- A diagonal system representing independent degrees of freedom of a same domain

**Notes:**
  - The cardinality alone of $I$ and $J$ does not prescribe whether their index space are distinct or shared. A square pattern can represent the map between two equally sized domains.


# 2. Pattern constructions
*This subsection describes how we generate examples with the properties we want.*


# 3. Pattern interactions
*Typical SpBLAS operations can involves several operands whose sparsity pattern can differ. This section describe what changes when we consider the interactions between these operands.*


# 4. Operation compatibility and case selection
*Described cases are not necessarily applicable to all operations, this section describes the admissible configurations and what each selected case exercise.*







# Below is DRAFT


| Properties          | Description                                      |
| ------------------- | ------------------------------------------------ |
| Structural symmetry |                                                  |
| Degree distribution |                                                  |
| Diagonal structure  | Wether diagonal elements are presents, can be:   |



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

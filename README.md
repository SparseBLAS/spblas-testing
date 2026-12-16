# Development of the Testing Suite

This document present a work-in-progress of the discussion around the design of an extensive SpBLAS testing suite. Presented elements are subject to changes.

## Testing layers

We propose to separate the testing suite in 4 distinct, and composable, layers:
1. Structural properties : *Index spaces, occupied coordinates, pattern construction, structural relationships between operands.*
2. Numerical properties : *Scalar types, value assignment, explicit zeros, cancellation, conditioning and numerical range.*
3. Storage representation : *CSR, CSC, COO, index and offset types, sorting, index bases, capacity and duplicates where permitted.*
4. Operation and validation: *Operation selection, supported API variants and execution sequences, stage contracts, expected results, validation criteria, and error conditions.*

Cross-layer constraints applies, and between each layers a filter has to prevent incompatible, and non-representative, combinations.

  Notes:
  - I rolled back from the "hierarchical" terminology as a deeper layer can have a selection impact on a surface one. For example; when testing SpGEMM we need to know the operation (layer 4) before choosing the compatibility index space of the two structural operands (layer 1).

# Orientation
1. [Framework for structural coverage](framework_structural_coverage.md)
2. ...
3. ...
4. [Operation and validation](operation_and_validation.md)



# Contributions wanted:
1. Discussions and validation of the responsability of each layers, critics on the boundaries of the proposed layers, and potential caveat/ommited components.

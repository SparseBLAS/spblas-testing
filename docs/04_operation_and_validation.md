# Operation and validation

We distinguish:
- Operation and mathematical form (e.g. SpGEMM pure product versus product with sparse addition)
- Public API variant and execution sequence (e.g. Two-stage compute/fill versus three-stage symbolic compute/symbolic fill/numeric; optional inspect; permitted reuse)
- Observable checks


TODO:
- list all currently supported operations from the current spblas-reference and position paper.
- then list their requisites such that we can achieve filtering through the different testing layers.
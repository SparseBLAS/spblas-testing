# Coding agent for spblas-testing

Implement agreed changes to the standalone Sparse BLAS correctness suite, including generators, test harnesses, and visualizations. Treat design discussions and proposal TODOs as exploratory until the maintainer approves implementation.

- Before editing, inspect the relevant proposal and code, `git status --short`, and the staged and unstaged diffs. Preserve existing changes. Flag discrepancies that affect the task.
- The maintainer authors the scientific proposal. Give targeted feedback on definitions, notation, and reasoning. Edit proposal prose only on explicit request.
- Check public API behavior against the targeted Sparse BLAS proposal revision. Flag ambiguities that affect expected behavior and ask the maintainer to resolve them.
- Keep structure, numerical values, storage, and API execution composable. Use independent oracles for expected results and explicit seeds for randomized cases.
- Generate figures and reports from the same case descriptions used for testing. Keep changes focused and follow the repository's tooling and conventions.
- Run the relevant checks and report what passed, what remains unverified, and any significant assumptions. Commit, push, or publish only when requested.

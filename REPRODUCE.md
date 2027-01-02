# JSCAD planner · Reproducibility exercise

**A mirrored component appears in the wrong plane. Which transformation changed its orientation?**

Use the [2 January 2027 source snapshot](https://github.com/Albertito-AI/jscad-planner/tree/016bc83c0b9064f68ee1a1d5147bd28dcfba7519). Write down your decision and the passage or value on which it depends before opening the guide.

<details>
<summary>Review the reasoning</summary>

Trace the origin, signed normal and axis orientation through the transform. Compare a known point before and after the operation.

**Boundary of the conclusion**
A visually symmetric result can conceal a reversed axis.

</details>

## Find the evidence

- [README.md](https://github.com/Albertito-AI/jscad-planner/blob/016bc83c0b9064f68ee1a1d5147bd28dcfba7519/README.md)
- [lib/resolve-reference-planes.ts](https://github.com/Albertito-AI/jscad-planner/blob/016bc83c0b9064f68ee1a1d5147bd28dcfba7519/lib/resolve-reference-planes.ts)

## Compare the workflow

Compare the decision above with the upstream project at a recorded revision.

Use [tscircuit/jscad-planner (upstream)](https://github.com/tscircuit/jscad-planner) as the reference point. Keep inputs and scoring criteria fixed. Record errors before comparing elapsed times.

- **Measure** Correct decisions, number of manual lookups and time until the supporting record is found.
- **Scope** Compare the shared task only. A fork may add a companion that upstream does not supply.

This is a comparison design. It makes no claim of superiority.

## Check a local copy

The following command checks the selected bytes at the linked revision from the repository root using GNU coreutils. It reads local files only. If a file differs, check the revision and line endings before relying on it. A later revision may legitimately differ.

```sh
sha256sum --check <<'DIGESTS'
00bac6d230dbd3795295deaa1ed5c3abc3a2e72f0e84c5d078d8f528de8b2bfc  README.md
a6b23bce8674f6072e55466ee4fc0ca9a3a94a5516aff6ebe11bcfdd181762e4  lib/resolve-reference-planes.ts
DIGESTS
```

These digests check the selected files. They cannot establish the correctness of a decision. Keep your source revision, evidence, decision and any unresolved issue together.

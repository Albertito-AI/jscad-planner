# Why did the reference plane move along the wrong axis?

Imagine that a design calls for the local origin to move ten units along
the x-axis and four along the y-axis. The transformed origin instead sits
four units above the original plane. Can a perfectly invertible matrix
still encode the wrong move?

This lesson examines the [optional transform checker](atlas_assist/README.md)
added to the Albertito-AI fork in [pull request 5](https://github.com/Albertito-AI/jscad-planner/pull/5).
The checker inspects one supplied matrix. No drawing or model is needed.

## Read the matrix one column at a time

The built-in example stores the matrix in column-major order. Each group
below is one column, read from top to bottom.

```json
{
  "matrix": [
    1, 0, 0, 0,
    0, 1, 0, 0,
    0, 0, 1, 0,
    10, 0, 4, 1
  ],
  "expected_translation": [10, 4, 0]
}
```

The first three columns leave the axes unchanged. The last column gives
the transformed origin. Counting from zero, entries 12, 13 and 14 read
`[10, 0, 4]`. The design brief expected `[10, 4, 0]`. Both translations
have the same length, so a distance-only check would miss the error.

From a trusted checkout with Python 3.10 or later, compare your reading
with the assistant and its [domain tests](atlas_assist/check_domain.py).

```sh
python3 -ISB atlas_assist/assist.py demo
python3 -ISB -m unittest discover -s atlas_assist -p 'check_domain.py'
```

The example passes the affine layout check. The linear part has determinant
one, so the transform is invertible. The sole warning concerns translation.

## Try it

Consider each change separately, starting from the original example.

1. Omit the expected translation. Will the checker still identify the wrong
   axis?
2. Copy the first column over the second. What happens to the determinant?
3. Change the second column to `[0, -1, 0, 0]`. Is this transform singular?
4. Move the 10 from entry 12 to entry 3, leaving zero at entry 12. Which
   check fails first?

## Answer key

1. No. The same matrix now passes without a warning. A design expectation
   makes the discrepancy detectable.
2. The two columns coincide. The determinant becomes zero and the transform
   collapses a direction.
3. The determinant becomes −1. This reverses orientation but preserves
   invertibility. Confirm that the reflection was intended.
4. The bottom row must read `[0, 0, 0, 1]` at positions 3, 7, 11 and 15.
   The [analysis code](atlas_assist/domain.py) reports a layout problem
   before computing the determinant.

The checker compares the parsed values exactly. A nearly singular transform
can still pass. Review numerical tolerances and the final composed frame
separately before relying on a placement.

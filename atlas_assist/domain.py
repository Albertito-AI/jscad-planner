"""Inspect a single reference transform. See lib/resolve-reference-planes.ts."""

from fractions import Fraction

DESCRIPTION = (
    "Check a JSCAD named reference plane's column-major transform for affine "
    "layout, singularity, orientation and an optional expected translation."
)
NUMBER = {"type": "number", "minimum": -1e12, "maximum": 1e12}
SCHEMA = {
    "type": "object", "additionalProperties": False, "required": ["matrix"],
    "properties": {
        "matrix": {"type": "array", "items": NUMBER, "minItems": 16, "maxItems": 16},
        "expected_translation": {"type": "array", "items": NUMBER, "minItems": 3, "maxItems": 3},
    },
}
EXAMPLE = {
    "matrix": [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 10, 0, 4, 1],
    "expected_translation": [10, 4, 0],
}


def analyse(data: dict) -> dict:
    matrix = data["matrix"]
    if matrix[3::4] != [0, 0, 0, 1]:
        return {"affine": False, "review": [
            "Check matrix order. Indices 3, 7, 11, 15 must be 0, 0, 0, 1. "
            "Translation belongs at 12, 13, 14."
        ]}
    # Exact determinant sign for the supplied JSON numbers, independent of
    # any later floating-point rounding by the geometry implementation.
    a, b, c, d, e, f, g, h, i = (
        Fraction(matrix[index]) for index in (0, 4, 8, 1, 5, 9, 2, 6, 10)
    )
    determinant = a * (e*i - f*h) - b * (d*i - f*g) + c * (d*h - e*g)
    review = []
    if not determinant:
        review.append("Singular transform. Restore independent axes before resolving the plane.")
    elif determinant < 0:
        review.append("Orientation reverses. Confirm that the reflection is intentional.")
    translation = matrix[12:15]
    if "expected_translation" in data and translation != data["expected_translation"]:
        review.append("Translation differs from the expected vector. Check axis order and units.")
    return {
        "affine": True, "singular": determinant == 0,
        "translation": translation, "review": review,
        "scope": "One matrix only. Exact comparison of parsed entries. "
                 "Check precision and the composed frame with resolveReferencePlanes.",
    }

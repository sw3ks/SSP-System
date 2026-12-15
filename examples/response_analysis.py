"""Demonstrate response scoring, descriptive metrics, and export.

Run with: python examples/response_analysis.py
The records below are synthetic examples, not participant data.
"""

from ssp import (
    PracticeResponse,
    accuracy_by_contrast,
    macro_accuracy,
    overall_accuracy,
    recommend_with_cold_start,
    responses_to_csv,
    summarize_by_contrast,
)


def main() -> None:
    responses = [
        PracticeResponse("contrast_A", True, "item_01"),
        PracticeResponse("contrast_A", False, "item_02"),
        PracticeResponse("contrast_B", True, "item_03"),
        PracticeResponse("contrast_B", True, "item_04"),
        PracticeResponse("contrast_B", False, "item_05"),
    ]

    print("Per-contrast accuracy:", accuracy_by_contrast(responses))
    print("Per-contrast counts:", summarize_by_contrast(responses))
    print("Overall accuracy:", overall_accuracy(responses))
    print("Macro accuracy:", macro_accuracy(responses))

    next_contrast = recommend_with_cold_start(
        ["contrast_A", "contrast_B", "contrast_C"],
        [],
    )
    print("Cold-start choice:", next_contrast)
    print("CSV preview:")
    print(responses_to_csv(responses), end="")


if __name__ == "__main__":
    main()

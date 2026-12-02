"""Run with: python examples/adaptive_demo.py"""

from ssp import ContrastPerformance, recommend_next_contrast


history = [
    ContrastPerformance("contrast_A", correct=8, total=10),
    ContrastPerformance("contrast_B", correct=5, total=10),
    ContrastPerformance("contrast_C", correct=9, total=10),
]

next_item = recommend_next_contrast(history)
print(f"Next contrast to practise: {next_item}")

# Python API Reference

The package exposes a small, deterministic software baseline for organizing
phonetic-practice responses. It is intended for software experiments and
teaching—not as a validated learning intervention.

## Record one response

```python
from ssp import PracticeResponse

response = PracticeResponse(
    contrast_id="vowel_pair_A",
    correct=True,
    item_id="stimulus_01",
)
```

Only a contrast label, correctness flag, and optional stimulus label are
stored. The model does not store a participant name, voice recording, or other
direct identifier.

## Summarize performance

```python
from ssp import PracticeResponse, accuracy_by_contrast, overall_accuracy
from ssp import macro_accuracy, summarize_by_contrast

responses = [
    PracticeResponse("vowel_pair_A", True),
    PracticeResponse("vowel_pair_A", False),
    PracticeResponse("vowel_pair_B", True),
]

print(accuracy_by_contrast(responses))
print(overall_accuracy(responses))
print(macro_accuracy(responses))
print(summarize_by_contrast(responses))
```

- **Overall accuracy** weights every response equally.
- **Macro accuracy** computes each contrast's accuracy first, then weights
  represented contrasts equally. Report which metric is used.
- Per-contrast summaries include correct and total counts, so small samples
  remain visible rather than being hidden by a percentage alone.
- Empty input returns `None` for overall and macro accuracy, and an empty
  mapping/list for grouped summaries.

These are descriptive task metrics. They do not by themselves measure
retention, transfer, or improvement caused by training.

## Select a practice contrast

```python
from ssp import ContrastPerformance, recommend_with_cold_start

history = [
    ContrastPerformance("vowel_pair_A", correct=8, total=10),
    ContrastPerformance("vowel_pair_B", correct=5, total=10),
]

next_contrast = recommend_with_cold_start(
    available_contrasts=["vowel_pair_A", "vowel_pair_B", "vowel_pair_C"],
    performance=history,
)
```

The scheduler selects an unobserved available contrast first (lexicographically
for reproducibility). Once all available contrasts have observations, it
selects the lowest observed accuracy; ties prefer fewer observations and then
the contrast ID. This is a transparent heuristic, not an evidence-backed
pedagogical policy. Compare it against a fixed-order baseline in any study.

## Export a session

```python
from pathlib import Path
from ssp import PracticeResponse, responses_to_csv, responses_to_json

responses = [PracticeResponse("vowel_pair_A", True, "stimulus_01")]
Path("responses.csv").write_text(responses_to_csv(responses), encoding="utf-8")
Path("responses.json").write_text(responses_to_json(responses), encoding="utf-8")
```

Exports preserve response order and include only the fields in
`PracticeResponse`. Choose storage, access, retention, and deletion controls
before collecting real participant data. Do not place identifiable learner
information in contrast or item labels.

## Reproducibility notes

- The selector is deterministic for identical inputs.
- Preserve the stimulus-set and protocol version separately in a study log.
- Predefine outcome metrics and analysis before inspecting study results.
- Keep participant-level data separate from public source control.
- See [Safety and Ethics](safety-and-ethics.md) and the
  [Research Plan](research-plan.md).

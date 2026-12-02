# Research Plan

This plan turns the concept into a sequence of testable, reviewable stages. It does not imply that any stage has been completed.

## Stage 0 — Evidence review

- Verify every reference in the bibliography.
- Separate direct evidence from analogy and theoretical motivation.
- Define the exact phonetic contrasts and learner population.

**Exit criterion:** a documented research question with traceable sources and explicit limitations.

## Stage 1 — Audio-only baseline

- Prepare a curated and licensed set of speech stimuli.
- Define a conventional playback condition.
- Specify a response format and pre-register primary outcome measures where appropriate.
- Pilot the task for clarity and data quality.

**Exit criterion:** reproducible baseline protocol and a documented data dictionary.

## Stage 2 — Isolated audio experiments

- Introduce one signal-processing condition at a time.
- Keep stimulus sets, task instructions, and evaluation consistent across conditions.
- Record software versions and configuration metadata.
- Compare outcomes against the baseline without assuming improvement.

**Exit criterion:** reproducible experiment with a clear comparison and analysis plan.

## Stage 3 — Audio-delivery comparison

- Compare conventional playback with the proposed bone-conduction delivery method.
- Control for stimulus level and other relevant confounds using qualified audio-engineering review.
- Document participant comfort and protocol limitations.

**Exit criterion:** a defensible comparison protocol and transparent report.

## Stage 4 — Adaptive training

- Begin with a transparent, rule-based baseline in src/ssp/adaptive.py.
- Compare adaptive sequencing with a fixed-sequence condition.
- Evaluate whether any observed gains generalize beyond practiced items.
- Only introduce machine-learning models when there is an appropriate dataset, rationale, and evaluation design.

**Exit criterion:** documented algorithm, baseline comparison, and error analysis.

## Out of scope for this implementation

The original concept mentions tVNS. This repository does not provide an implementation or instructions for electrical stimulation. Any future investigation would require independent scientific review, qualified clinical and engineering oversight, formal ethics review, and applicable regulatory approvals. It is not part of the software roadmap for the current safe baseline.

## Reporting checklist

- [ ] Research question and hypotheses stated before analysis.
- [ ] Inclusion criteria and participant safeguards documented.
- [ ] Stimuli and protocol versioned.
- [ ] Primary and secondary outcomes defined.
- [ ] Analysis method documented.
- [ ] Null findings and limitations reported.
- [ ] Data minimization and retention rules documented.

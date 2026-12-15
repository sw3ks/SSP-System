<div align="center">

![SSP-System hero](assets/ssp-hero.svg)

# SSP-System

### Synthetic Phonetic Plasticity System

**An exploratory research project at the intersection of phonetic learning, audio signal design, and adaptive practice.**

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![Status](https://img.shields.io/badge/status-research%20concept-8b7cf6?style=flat-square)](docs/prototype-status.md)
[![Safety](https://img.shields.io/badge/safety-research%20only-e0a13a?style=flat-square)](docs/safety-and-ethics.md)

[Concept](docs/concept.md) · [Architecture](docs/system-architecture.md) · [Research plan](docs/research-plan.md) · [Safety](docs/safety-and-ethics.md)

</div>

---

## The idea

Some learners find it difficult to distinguish speech sounds that do not map neatly onto the sound categories of their first language. SSP-System explores whether **structured phonetic practice**, carefully evaluated audio conditions, and adaptive exercise selection can support that learning process.

The project is currently a **research concept with an initial software scaffold**. Its proposed mechanisms are hypotheses, not established benefits.

## At a glance

| Research direction | What we want to investigate | Current status |
|---|---|---|
| Stochastic resonance (SR) | Whether a controlled audio-noise condition changes access to weak phonetic cues | Hypothesis; no validated processing configuration |
| Bone-conduction audio | Whether an alternative playback modality changes task performance | Proposed comparison |
| Adaptive practice | Whether exercise sequencing based on learner performance is useful | Transparent Python baseline included |
| tVNS | Mentioned in the original concept as a possible neuromodulation direction | Not implemented; outside the current software scope |

## System map

![SSP-System high-level architecture](assets/system-overview.svg)

The intended research loop is deliberately measurable: define a contrast, present a controlled audio condition, collect a response, analyze performance, and refine the next exercise.

![SSP-System research loop](assets/research-cycle.svg)

## What is in this repository?

| Path | Purpose |
|---|---|
| [docs/concept.md](docs/concept.md) | Rationale, proposed modalities, and research questions |
| [docs/system-architecture.md](docs/system-architecture.md) | High-level system architecture and signal flow |
| [docs/prototype-status.md](docs/prototype-status.md) | Clear separation between proposed and implemented work |
| [docs/research-plan.md](docs/research-plan.md) | Staged path from literature review to controlled evaluation |
| [docs/safety-and-ethics.md](docs/safety-and-ethics.md) | Safety boundaries, participant protection, and data handling |
| [research/references.md](research/references.md) | References from the original concept, pending verification |
| [src/ssp/adaptive.py](src/ssp/adaptive.py) | Small deterministic baseline for choosing the next practice contrast |
| [examples/adaptive_demo.py](examples/adaptive_demo.py) | Runnable example |
| [tests/test_adaptive.py](tests/test_adaptive.py) | Unit tests for the baseline selector |
| [assets/](assets/) | Project identity and architecture illustrations |

## Try the software scaffold

The current code is intentionally small and transparent. It is **not a trained AI model** and does not claim to optimize language learning. It simply selects the contrast with the lowest observed accuracy, with deterministic tie-breaking.

```bash
git clone https://github.com/sw3ks/SSP-System.git
cd SSP-System

python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

python -m pip install -e .
python examples/adaptive_demo.py
```

Expected output:

```text
Next contrast to practise: contrast_B
```

Run the tests:

```bash
python -m pip install pytest
pytest
```

### How the baseline selector works

```python
from ssp import ContrastPerformance, recommend_next_contrast

history = [
    ContrastPerformance("contrast_A", correct=8, total=10),
    ContrastPerformance("contrast_B", correct=5, total=10),
    ContrastPerformance("contrast_C", correct=9, total=10),
]

print(recommend_next_contrast(history))  # contrast_B
```

The selector ranks contrasts by observed accuracy. It is a starter baseline for experimentation—not a validated pedagogical method. See [the implementation](src/ssp/adaptive.py).

## Research roadmap

- [ ] Verify the references and refine the evidence base.
- [ ] Define target phonetic contrasts and measurable outcomes.
- [ ] Establish a conventional-audio baseline.
- [ ] Test audio-processing conditions one at a time.
- [ ] Compare conventional and bone-conduction playback under a controlled protocol.
- [ ] Evaluate adaptive sequencing against a fixed-sequence baseline.
- [ ] Publish methods, limitations, and null findings transparently.

See the full [research plan](docs/research-plan.md).

## Scientific integrity

We distinguish four things throughout this repository:

- **Source-described:** what appeared in the original project concept.
- **Proposed:** a direction that may be investigated.
- **Implemented:** code or functionality that currently exists in this repository.
- **Validated:** a claim supported by appropriately designed and documented evidence.

A proposed mechanism is not proof of an effect. A component list is not proof of a working device. A software demo is not proof of improved learning.

## Safety and scope

SSP-System is an educational research concept—not a medical device, treatment, or clinically validated system.

The original concept mentions tVNS. This repository intentionally provides **no stimulation circuit, wiring, electrode placement, electrical parameters, or usage instructions**. Neuromodulation is not part of the current software implementation and must not be attempted on the basis of this project. Any future investigation would require independent scientific review, qualified clinical and engineering oversight, formal ethics review, and all applicable approvals.

Any audio-based study also needs an appropriate hearing-safety protocol, informed consent, data minimization, and participant-protection procedures. Read [Safety and Ethics](docs/safety-and-ethics.md).

## Current maturity

<sub>Concept documentation + initial software scaffold. No validated experimental results or verified working hardware are claimed.</sub>

---

<div align="center">

**SSP-System** · Research first. Measure carefully. Report honestly.

</div>


## Expanded software baseline

The Python scaffold now also includes validated response records, per-contrast and overall descriptive metrics, a deterministic cold-start scheduler, and CSV/JSON exports. These are software utilities, not validated learning outcomes. See [API reference](docs/api-reference.md) and run `python examples/response_analysis.py` for a synthetic end-to-end example.

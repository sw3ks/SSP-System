# Prototype Status

![SSP-System research cycle](../assets/research-cycle.svg)

## Current maturity

**Current stage: concept documentation + initial software scaffold.**

The supplied project document describes an intended system and proposed modalities. It does not establish that a complete device, firmware, AI model, or validated experiment has been built.

## Status by subsystem

| Subsystem | Status | Evidence |
|---|---|---|
| Project concept | Documented | Based on the supplied concept document |
| Stochastic-resonance audio processing | Research hypothesis | No verified algorithm, parameter set, or result supplied |
| Bone-conduction delivery | Proposed | Requires controlled comparison with conventional audio |
| Adaptive learning | Initial software baseline | Transparent rule-based selector in `src/ssp/adaptive.py`; not a trained AI model |
| tVNS | Unvalidated research mention | Not implemented or approved for use; outside current software scope |
| Firmware / embedded hardware | Not documented | No verified firmware or hardware test results supplied |
| Experimental results | Not available | No measured efficacy data supplied |

## Implemented in this repository

- Python package scaffold.
- Deterministic exercise selector based on observed contrast accuracy.
- Runnable example.
- Unit tests for the selector.
- Architecture diagrams and staged research documentation.

The code has not been presented as a validated learning intervention. Test coverage and experimental effectiveness have not been measured.

## What would count as progress

1. Verify the scientific references and refine the research question.
2. Define target phonetic contrasts and measurable outcomes.
3. Establish and test an audio-only baseline.
4. Document audio processing as a reproducible, isolated experimental condition.
5. Evaluate conventional versus bone-conduction playback under an appropriate protocol.
6. Compare adaptive sequencing with a fixed-sequence baseline.
7. Publish methods, limitations, and results, including null findings.

## Evidence policy

Do not describe a feature as implemented, tested, working, or effective unless the repository contains verifiable implementation or experimental evidence supporting that description. Do not report performance metrics until they have been measured and the method is documented.

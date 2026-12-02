# System Architecture

![High-level SSP-System architecture](../assets/system-overview.svg)

This document describes a proposed research architecture. It is not a construction guide or validated engineering specification.

## Functional layers

| Layer | Responsibility | Evidence / implementation status |
|---|---|---|
| Training content | Curated speech samples, phonetic labels, prompts, and metadata | Proposed |
| Audio processing | Conventional baseline and isolated experimental audio conditions | Research plan only |
| Audio delivery | Conventional playback and optional bone-conduction comparison | Proposed |
| Adaptive exercise logic | Select practice items based on learner responses | A small deterministic Python baseline exists |
| Evaluation and data handling | Measure performance and protect participant data | Protocol not yet implemented |

## Proposed signal flow

```mermaid
flowchart LR
    A[Select phonetic item] --> B[Load sample + metadata]
    B --> C[Choose assigned audio condition]
    C --> D[Present through playback modality]
    D --> E[Capture learner response]
    E --> F[Calculate task metrics]
    F --> G[Select next exercise]
    G --> A
```

## Research cycle

![Research cycle](../assets/research-cycle.svg)

## Adaptive baseline

The repository includes a transparent rule-based baseline in `src/ssp/adaptive.py`. It selects the contrast with the lowest observed accuracy. It is intentionally simple so that its behavior can be inspected and tested.

It does not include:
- a trained machine-learning model;
- a learner profile database;
- speech recognition or phoneme classification;
- a validated learning strategy.

## Hardware status

The supplied concept mentions an ESP32-S3-based controller, an audio amplifier module, bone-conduction transducers, and a battery-powered enclosure. These are concept-level references only; they are not a verified bill of materials or proof of a working prototype.

The source also lists components associated with an electrical-stimulation subsystem. This repository intentionally does not document its circuit, connections, electrode configuration, or operating parameters.

## Open engineering questions

- What audio format, sampling rate, and playback latency are required?
- How will audio conditions be calibrated and logged?
- How will the system synchronize prompts, playback, and response capture?
- What objective criteria will determine whether adaptation is beneficial?
- What privacy and security controls are required for learner data?

## Architecture principle

Start with a safe, conventional-audio baseline. Add experimental audio-processing or delivery conditions only when they can be isolated, measured, and compared reproducibly.

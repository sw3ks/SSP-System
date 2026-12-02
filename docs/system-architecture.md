# High-Level System Architecture

This document describes a proposed architecture for research planning. It is not a construction guide or validated engineering specification.

## Functional layers

### 1. Training content
- Curated speech samples for selected phonetic contrasts.
- Consistent prompts and response formats.
- Metadata describing language, speaker, phonetic target, and recording conditions.

### 2. Audio processing
- A conventional playback path as the baseline.
- An experimental signal-processing path for testing stochastic-resonance hypotheses.
- Versioned processing configurations so that experiments can be reproduced.

### 3. Audio delivery
- Conventional headphones or speakers for baseline comparisons.
- Bone-conduction audio as an optional comparison modality.
- Delivery modality must be recorded for each experiment.

### 4. Adaptive exercise logic
- Collect learner responses and calculate task-level performance.
- Select subsequent exercises using documented, reproducible rules.
- Keep model-assisted recommendations separate from measured outcomes.
- Do not claim an AI model exists until its implementation and evaluation are documented.

### 5. Evaluation and data handling
- Store only data needed for the research question.
- Use informed consent and age-appropriate safeguards.
- Define retention, access, and deletion policies before collecting participant data.
- Report aggregate results and limitations.

## Proposed signal flow

1. Select a phonetic training item.
2. Load the corresponding audio sample and metadata.
3. Apply the assigned experimental audio condition, if any.
4. Present the sample through the assigned playback modality.
5. Record the learner's response.
6. Calculate performance metrics.
7. Select the next exercise according to a documented adaptation policy.
8. Export de-identified evaluation data for analysis.

## Hardware status

The supplied concept mentions an ESP32-S3-based controller, an audio amplifier module, bone-conduction transducers, and a battery-powered enclosure. These are concept-level references only; they are not a verified bill of materials or proof of a working prototype.

The source also lists components associated with an electrical-stimulation subsystem. This repository intentionally does not document its circuit, connections, electrode configuration, or operating parameters.

## Open engineering questions

- What audio format, sampling rate, and playback latency are required?
- How will the audio conditions be calibrated and logged?
- How will the system synchronize prompts, playback, and response capture?
- What objective criteria will determine whether adaptation is beneficial?
- What privacy and security controls are required for learner data?

## Architecture principle

Start with a safe, conventional-audio baseline. Add experimental audio-processing or delivery conditions only when they can be isolated, measured, and compared reproducibly.

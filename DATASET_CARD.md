# ScamShield AI — Dataset Card

## Overview

A synthetic instruction dataset developed for training and evaluating an explainable scam and financial fraud detection language model.

## Dataset Composition

| Risk Level | Training | Evaluation |
|---|---:|---:|
| HIGH | 600 | 50 |
| MEDIUM | 240 | 20 |
| LOW | 360 | 20 |
| Total | 1,200 | 90 |

## Dataset Generation

The initial datasets were generated using Adaption's synthetic dataset generation capabilities.

The data was cleaned, standardised, deduplicated and rebalanced to improve classification consistency and representation of legitimate and ambiguous messages.

## Dataset Structure

Each labelled example contains an instruction prompt and expected structured JSON response.

The response contains:

- risk_level
- scam_type
- red_flags
- recommended_action

## Quality Assessment

- Structural validation pass rate: 100%.
- Identical normalised train/test prompts: 0.
- Adaption quality score: 9/10.
- Adaption quality grade: A.

The evaluation dataset was held out from training.

## Intended Language Coverage

- English
- Hindi
- Hinglish
- Kannada-English mixed messages

Language-specific performance remains unverified.

## Limitations

The datasets contain synthetic and template-generated examples. Structural correctness does not guarantee semantic correctness or real-world representativeness.

Exact duplicate checks do not eliminate all possible semantic overlap.

The datasets should be used for research, experimentation and fraud-awareness model development.

## Resources

- Model: https://huggingface.co/AdhiAviRane/ScamShield-AI
- Evaluation: https://www.kaggle.com/code/adhiar/scamshield-ai-model-evaluation-and-benchmark
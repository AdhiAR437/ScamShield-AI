# ScamShield AI

An explainable multilingual language model for detecting potential digital scams and financial fraud in the Indian context.

## Problem Statement

Traditional spam detection systems often rely on binary classification and keyword-based filtering. ScamShield AI aims to provide contextual risk assessment, explainable warning signs and actionable safety recommendations.

## Features

- Three-level risk classification
- Detection of nine scam categories
- Multilingual message analysis
- Structured JSON responses
- Explainable fraud indicators
- Context-aware safety recommendations
- Handling of legitimate and ambiguous messages

## Technology Stack

- Adaption Adaptive Data
- Adaption AutoScientist
- Supervised fine-tuning
- Python
- Hugging Face
- Kaggle

## Dataset Engineering

The initial synthetic dataset contained 1,000 training examples and 150 evaluation examples. Structural validation identified JSON formatting issues, inconsistent classifications and significant class imbalance.

To address these issues, a reproducible data preparation pipeline was developed to clean, standardise, deduplicate and rebalance the training data.

### Final Dataset

- Training examples: 1,200
- Independent evaluation examples: 90
- High-risk training examples: 600
- Medium-risk training examples: 240
- Low-risk training examples: 360
- Structural validation pass rate: 100%
- Identical normalised train/test prompts: 0
- Adaption dataset quality score: 9/10

The dataset includes synthetic and template-generated examples. Structural validation does not guarantee semantic correctness or real-world generalisation.

The evaluation dataset is excluded from model training.

## Evaluation Metrics

- Classification accuracy
- Precision
- Recall
- Macro F1 score
- False positive rate
- JSON response validity

## Limitations

ScamShield AI is an experimental research model. It identifies potential warning signs but cannot independently verify sender identities, websites or financial transactions.

## Project Status

Dataset generation is in progress. Model training and evaluation results are pending.

Developed for the Adaptive Intelligence Challenge by Adaption and HackCulture.

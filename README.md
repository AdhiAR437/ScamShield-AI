# ScamShield AI

An explainable, specialised language model for detecting potential digital scams and financial fraud in Indian digital communications.

Developed for the Adaptive Intelligence Challenge by Adaption and HackCulture.

## Project Links

- [Hugging Face Model](https://huggingface.co/AdhiAviRane/ScamShield-AI)
- [Kaggle Evaluation Notebook](https://www.kaggle.com/code/adhiar/scamshield-ai-model-evaluation-and-benchmark)
- [Kaggle Model](https://www.kaggle.com/models/adhiar/scamshield-ai)
- [GitHub](https://github.com/AdhiAR437/ScamShield-AI)

## Problem Statement

Traditional spam detection systems often rely on binary classification and keyword-based filtering. ScamShield AI provides contextual risk assessment, explainable warning signs, scam classification and actionable safety recommendations.

## Features

- Three-level risk classification: HIGH, MEDIUM and LOW.
- Detection of nine scam categories.
- Structured JSON responses.
- Explainable fraud indicators.
- Context-aware safety recommendations.
- Designed for multilingual Indian communications.
- Handling of legitimate and ambiguous messages.

## Technology Stack

- Qwen3.5-2B
- LoRA and supervised instruction fine-tuning
- Adaption Adaptive Data
- Adaption AutoScientist
- Python
- PyTorch
- Hugging Face Transformers
- PEFT
- Kaggle GPU

## Model Development Pipeline

1. Synthetic dataset generation.
2. Dataset validation and quality assessment.
3. Data cleaning, standardisation and balancing.
4. Adaptive Data optimisation.
5. Supervised instruction fine-tuning using AutoScientist.
6. LoRA adapter export.
7. Independent baseline and fine-tuned model evaluation.
8. Public model publishing.

## Dataset Engineering

The original datasets contained 1,000 training examples and 150 evaluation examples. Structural validation identified JSON formatting issues, inconsistent classifications and significant class imbalance.

The datasets were cleaned, standardised, deduplicated and rebalanced before fine-tuning.

| Dataset Property | Value |
|---|---:|
| Final training examples | 1,200 |
| Held-out evaluation examples | 90 |
| High-risk training examples | 600 |
| Medium-risk training examples | 240 |
| Low-risk training examples | 360 |
| Structural validation pass rate | 100% |
| Identical normalised train/test prompts | 0 |
| Adaption data quality score | 9/10 |

## Training Configuration

| Parameter | Value |
|---|---|
| Architecture | Qwen3.5-2B |
| Fine-tuning method | LoRA |
| LoRA rank | 16 |
| LoRA alpha | 32 |
| Training platform | Adaption AutoScientist |
| Model format | PEFT / SafeTensors |

## Evaluation Results

Independent evaluation was conducted on 90 held-out synthetic examples using Kaggle GPUs.

| Metric | Base Model | ScamShield AI | Improvement |
|---|---:|---:|---:|
| Risk accuracy | 73.33% | 93.33% | +20.00 pp |
| Scam category accuracy | 57.78% | 78.89% | +21.11 pp |
| Macro F1 | 58.87% | 91.82% | +32.95 pp |
| High-risk precision | 78.13% | 96.00% | +17.88 pp |
| High-risk recall | 100% | 96.00% | -4.00 pp |
| JSON schema validity | 88.89% | 100% | +11.11 pp |

### Key Achievements

- 75% reduction in incorrect or invalid risk classifications.
- 100% JSON schema compliance on the benchmark.
- 75% comparative win rate in AutoScientist's separate built-in evaluation.
- Medium-risk F1 improved from 0% to 84.21%.

## Model Performance Comparison

![Model Comparison](results/charts/model_comparison.png)

## Training Results

![AutoScientist Win Rate](results/charts/win-rates.png)

![Training Loss](results/charts/train-eval-loss.png)

![Learning Rate](results/charts/train-eval-learning-rate.png)

![Gradient Norm](results/charts/train-eval-gradient-norm.png)

## Example Response

```json
{
  "risk_level": "HIGH",
  "scam_type": "JOB_SCAM",
  "red_flags": [
    "Unrealistic earnings",
    "Advance registration fee"
  ],
  "recommended_action": "Avoid sending money and independently verify the employer."
}
```

This is an illustrative response format.

## Evaluation Reproduction

```bash
python evaluate_scamshield.py --test data/test_v3.csv --base results/base_predictions.jsonl --trained results/trained_predictions.jsonl --output results/evaluation_results.json
```

The corresponding ground-truth dataset and prediction files are required to reproduce these metrics.

## Base Model Provenance

The exported adapter references togethercomputer/Qwen3.5-2B. Independent evaluation successfully loaded the adapter using Qwen/Qwen3.5-2B. Exact checkpoint equivalence remains unverified.

## Limitations

- The evaluation benchmark contains only 90 synthetic examples.
- Real-world fraud detection performance has not been established.
- Multilingual performance requires further validation.
- Two high-risk messages were incorrectly classified as medium risk.
- Two medium-risk messages were incorrectly classified as low risk.
- The model cannot independently verify identities, websites or financial transactions.

ScamShield AI is an experimental decision-support tool, not a definitive fraud verification system.

## Project Status

- Dataset engineering: Completed
- Adaptive Data optimisation: Completed
- Model fine-tuning: Completed
- Independent evaluation: Completed
- Hugging Face publishing: Completed
- Kaggle publishing: Completed

## Acknowledgements

Developed for the Adaptive Intelligence Challenge by Adaption and HackCulture.

**ScamShield AI — Making digital fraud easier to recognise through explainable artificial intelligence.**
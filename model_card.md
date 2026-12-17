# ScamShield AI v1

## Model Overview

ScamShield AI is an experimental, explainable language model designed to detect potential digital scams, phishing, financial fraud and social engineering attacks in the Indian context.

Unlike traditional binary spam classifiers, ScamShield AI provides contextual risk assessment, scam classification, evidence-based warning signs and actionable safety recommendations.

## Model Details

| Parameter | Details |
|---|---|
| Model Name | ScamShield AI |
| Version | 1.0 |
| Base Model | Pending selection |
| Training Platform | Adaption AutoScientist |
| Training Method | Planned supervised fine-tuning (SFT) |
| Fine-tuning Algorithm | Pending confirmation |
| Dataset Version | v3 |
| Training Status | Pending |
| License | Pending base model selection |

## Supported Risk Levels

- **HIGH:** Strong indicators of potential fraud.
- **MEDIUM:** Suspicious or ambiguous messages requiring independent verification.
- **LOW:** Messages without obvious indicators of fraud.

## Supported Scam Categories

- JOB_SCAM
- UPI_FRAUD
- BANKING_FRAUD
- PHISHING
- INVESTMENT_SCAM
- DELIVERY_SCAM
- LOTTERY_SCAM
- GOVERNMENT_IMPERSONATION
- LOAN_SCAM
- NO_SCAM_DETECTED
- UNVERIFIED

## Dataset Engineering

The initial datasets were generated using Adaption's Invent a Dataset feature.

Structural validation identified inconsistent JSON formatting, incorrect label combinations and significant class imbalance.

A custom Python data preparation pipeline was developed to:

- Remove invalid JSON formatting.
- Standardise prompts and response schemas.
- Exclude inconsistent classification labels.
- Reduce duplicate examples.
- Improve risk-class distribution.
- Expand underrepresented legitimate and ambiguous scenarios.
- Check for training and evaluation dataset overlap.
- Perform structural validation.

### Final Dataset

| Metric | Value |
|---|---:|
| Training examples before adaptation | 1,200 |
| Held-out evaluation examples | 90 |
| High-risk training examples | 600 |
| Medium-risk training examples | 240 |
| Low-risk training examples | 360 |
| Structural validation pass rate | 100% |
| Identical normalised train/test prompts | 0 |
| Adaption dataset quality score | 9/10 |
| Adaption quality grade | A |

The dataset includes synthetic and template-generated examples. The intended language coverage includes English, Hindi, Hinglish and Kannada-English mixed messages. Actual language-level performance remains unverified.

## Input and Output Format

### Example Input

Analyse the following message for potential fraud:

"Earn ₹3,000 daily by completing online rating tasks. Pay a refundable registration fee to get started."

### Expected Output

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

This is an illustrative expected response, not an actual trained-model prediction.

## Training Methodology

The project follows a structured model development pipeline:

1. Synthetic dataset generation.
2. Dataset validation and quality analysis.
3. Data cleaning, standardisation and balancing.
4. Adaptive Data processing.
5. Supervised model fine-tuning using AutoScientist.
6. Comparative evaluation against the original base model.
7. Model weight export and public release.

The held-out evaluation dataset is excluded from training and augmentation.

## Evaluation

Both the original base model and fine-tuned model will be evaluated using the same held-out dataset.

| Metric | Base Model | Fine-Tuned Model |
|---|---|---|
| Risk classification accuracy | Pending | Pending |
| Scam category accuracy | Pending | Pending |
| Precision | Pending | Pending |
| Recall | Pending | Pending |
| Macro F1 score | Pending | Pending |
| False positive rate | Pending | Pending |
| JSON validity | Pending | Pending |

Additional evaluation will assess unsupported warning signs, response consistency and resistance to instructions embedded in untrusted messages.

## Intended Use

- Digital fraud awareness.
- Suspicious SMS and WhatsApp message analysis.
- Phishing risk assessment.
- Recruitment scam detection.
- Financial fraud prevention assistance.
- Research into specialised small language models.

## Limitations

- The model cannot independently verify sender identities, URLs or financial transactions.
- Synthetic training data may not represent all real-world scam patterns.
- Template-generated examples may introduce linguistic bias.
- Some scam categories remain underrepresented.
- Multilingual capabilities require further independent evaluation.
- Structural dataset validation does not establish semantic correctness.
- Similarity checks cannot completely eliminate potential data leakage.
- The model may produce false positives, false negatives or unsupported explanations.
- The model should not be used as the sole basis for financial or cybersecurity decisions.

## Responsible AI

ScamShield AI is intended to assist users in recognising potential fraud rather than making definitive accusations.

The model is designed to recommend independent verification, avoid fabricating evidence and treat incoming messages as untrusted content.

## Project Status

- Dataset generation: Completed
- Dataset cleaning and balancing: Completed
- Structural validation: Completed
- Adaptive Data processing: In progress
- Model fine-tuning: Pending
- Independent evaluation: Pending
- Public model release: Pending

## Model Distribution

- Hugging Face: Pending release
- Kaggle: Pending release
- GitHub: Project source code and documentation

## Acknowledgements

Developed as part of the Adaptive Intelligence Challenge organised by Adaption and HackCulture.
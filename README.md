# ASHA-STRUCT
### Reliable AI-Powered Healthcare Visit Note Structuring

**Turning informal healthcare visit notes into structured, machine-readable records.**

ASHA-STRUCT is an AI model customization project designed to transform informal healthcare visit notes, including Kannada-English code-mixed text, into consistent structured JSON records.

The project focuses on a critical challenge in healthcare digitization: extracting accurate information from unstructured notes while handling missing values, corrections, negations, and ambiguity without inventing patient information.

---

## The Problem

Community healthcare workers often record patient visits using informal notes, abbreviations, and mixed-language expressions.

Converting these notes into structured digital records manually can be time-consuming and inconsistent.

ASHA-STRUCT explores how specialized AI models can automate this information extraction process while preserving data accuracy and uncertainty.

## Our Solution

ASHA-STRUCT converts unstructured healthcare visit notes into standardized JSON records containing:

- Patient name
- Age
- Pregnancy month
- Blood pressure
- Weight
- Medicines given
- Next visit day
- Fields requiring verification

### Example

**Input:**
```text
Lakshmi age 24, 6 months pregnant, BP 130/85,
weight not checked, iron tablets given,
next visit Monday.
```

**Expected structured output:**
```json
{
  "name": "Lakshmi",
  "age": 24,
  "pregnancy_month": 6,
  "bp": "130/85",
  "weight_kg": null,
  "medicine_given": "iron tablets",
  "next_visit": "Monday",
  "needs_check": []
}
```

## Key Innovations

### 1. Uncertainty-Aware Extraction
Missing information is represented as `null` rather than being guessed.

### 2. Correction Handling
When a healthcare note contains a clear correction, the corrected value takes priority.

### 3. Negation Awareness
Statements such as "weight not checked" are distinguished from actual measurements.

### 4. Ambiguity Detection
Contradictory or unclear information is flagged through `needs_check` for human verification.

### 5. Kannada-English Code-Mixed Input
The project targets informal multilingual healthcare documentation rather than relying exclusively on formal English.

## Technology Stack

- **Adaption:** Dataset preparation, adaptation, augmentation, and model customization workflow.
- **Python:** Dataset processing and evaluation.
- **CSV:** Structured training and evaluation datasets.
- **Qwen 3.5 4B:** Selected candidate base model for experimentation and customization.

## Dataset

The project uses fictional, synthetic healthcare examples. No real patient records are used.

| Dataset | Purpose | Records |
|---|---|---:|
| ASHA Seed Dataset | Initial dataset preparation | 20 |
| ASHA Test Dataset | Independent evaluation | 50 |
| Similar-row Augmentation | Dataset expansion experiment | 980 requested |

The evaluation dataset is kept separate from the training workflow to reduce data leakage.

## Evaluation Strategy

ASHA-STRUCT focuses on three important evaluation dimensions:

1. **Valid JSON Rate:** Whether generated outputs follow the required JSON structure.
2. **Field-Level F1:** How accurately individual fields are extracted.
3. **Invented-Value Rate:** Whether the system introduces information that was not present in the input.

The evaluation script is included in this repository.

## Project Structure

```text
ASHA-STRUCT/
│
├── README.md
├── asha_seed_20.csv
└── score.py
```

The held-out evaluation dataset is maintained separately.

## Responsible AI

ASHA-STRUCT is an information-extraction research prototype, not a diagnostic or treatment recommendation system.

- Uses synthetic data.
- Does not diagnose medical conditions.
- Does not recommend medicines.
- Preserves missing information.
- Flags uncertainty for human verification.
- Requires human review before extracted information is used in real healthcare workflows.

## Current Development Status

| Component | Status |
|---|---|
| Problem definition and extraction schema | Completed |
| Synthetic seed dataset | Prepared |
| Initial dataset adaptation | Completed |
| Dataset augmentation | In progress |
| Custom model training | Planned |
| Independent model evaluation | Planned |
| Model publication | Planned |

We aim to develop and evaluate a specialized model that makes healthcare documentation more structured, consistent, and reliable.

---

**ASHA-STRUCT — Making Healthcare Documentation Smarter, One Note at a Time.**

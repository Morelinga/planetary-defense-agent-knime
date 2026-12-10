# Planetary Defense Agent (KNIME + Groq)

An agentic AI system built in **KNIME Analytics Platform** and **Python** for **Near-Earth Object (NEO) Hazard Assessment** and **Kinetic Deflection Analysis** using NASA NeoWs data.

Developed by **Grupo G19 — EIACD (2025/2026), FCUP**.

> **Presentation:** [EIACD Project - Asteroid Hazard Agent (1).pdf](docs/EIACD%20Project%20-%20Asteroid%20Hazard%20Agent%20(1).pdf)

---

## Overview

The **Asteroid Hazard Assessment Agent** combines a **Random Forest** classification pipeline (trained with SMOTE class balancing) with a **conversational LLM agent** (LLaMA 3.3 via Groq / OpenAI-compatible API in KNIME's `Agent Prompter`) that autonomously orchestrates four modular KNIME tool workflows:

1. **`asteroid_lookup`** — Retrieves historical asteroid orbital/physical parameters by ID or name from the NASA NeoWs dataset.
2. **`asteroid_predictor1`** — Classifies an asteroid as **Hazardous** or **Non-Hazardous** using the trained Random Forest model.
3. **`asteroid_confidence1`** — Extracts the Bayesian/statistical prediction probability from the Random Forest model for transparency.
4. **`asteroid_deflection`** — Executes a Python script node to estimate asteroid diameter, mass, and the kinetic impactor mass required for deflection.

### Sequential Agent Flow

```text
User Input (Natural Language) -> Agent Prompter (LLaMA 3.3 via Groq)
  ├── asteroid_lookup      (Optional historical lookup by ID/Name)
  ├── asteroid_predictor1  (Hazardous vs. Non-Hazardous classification)
  ├── asteroid_confidence1 (Prediction confidence / probability)
  └── asteroid_deflection  (Kinetic impactor mass calculation if hazardous)
-> Natural Language Diagnostic Response
```

---

## Physical & Mathematical Model

### 1. Random Forest Hazard Classification (`Planetary Defense Agent`)

The classification model is trained on NASA Near-Earth Object Web Service (NeoWs) orbital and physical parameters, including:
- **Absolute Magnitude ($H$):** Brightness and estimated size
- **Eccentricity:** Orbital shape
- **Relative Velocity:** Potential impact speed ($\text{km/s}$)
- **Miss / Approach Distance:** Proximity to Earth's orbit ($\text{AU}$)

Class imbalance is addressed with **SMOTE** (`SMOTE (#12)`) after `Table Partitioner (#15)`, followed by `Random Forest Learner (#9)`, `Random Forest Predictor (#11)`, and `Scorer (#10)`.

Reported evaluation metrics (from project presentation):
- **Accuracy:** 96%
- **Precision:** 92%
- **Recall:** 87%
- **AUC Score:** 0.94

### 2. Kinetic Deflection Model (`scripts/asteroid_deflection.py`)

Given an asteroid's Absolute Magnitude $H$, the Python node estimates its diameter, mass, and required kinetic impactor mass:

- **Diameter ($d$, in $\text{km}$):**
  $$d_{\text{km}} = \frac{1328}{\sqrt{A}} \cdot 10^{-0.2 H}$$
  where $A = 0.15$ is the assumed mean albedo for rocky asteroids.
- **Volume & Mass (assuming spherical geometry and density $\rho = 2500\ \text{kg/m}^3$):**
  $$V = \frac{4}{3} \pi \left(\frac{d_{\text{m}}}{2}\right)^3, \qquad M = V \cdot \rho$$
- **Momentum Transfer & Required Impactor Mass ($m$):**
  $$\Delta v = \frac{m}{M} \cdot \beta \cdot v_r \implies m = \frac{M \cdot \Delta v}{v_{\text{probe}}}$$
  In `scripts/asteroid_deflection.py`, the standard modeling constants are $\Delta v = 0.02\ \text{m/s}$ and $v_{\text{probe}} = 15\,000\ \text{m/s}$ ($15\ \text{km/s}$), with outputs reported in meters and metric tons (`Diametro_Estimado_Metros`, `Massa_Asteroide_Toneladas`, `Massa_Sonda_Necessaria_Toneladas`).

---

## Workflow Diagrams

### Training Pipeline (`Planetary Defense Agent`)
![Planetary Defense Agent Training Workflow](results/workflow_planetary_defense_agent.svg)

### Tool 1: Hazard Prediction (`asteroid_predictor1`)
![Asteroid Predictor Workflow](results/workflow_asteroid_predictor.svg)

### Tool 2: Prediction Confidence (`asteroid_confidence1`)
![Asteroid Confidence Workflow](results/workflow_asteroid_confidence.svg)

### Tool 3: Historical Lookup (`asteroid_lookup`)
![Asteroid Lookup Workflow](results/workflow_asteroid_lookup.svg)

### Tool 4: Kinetic Deflection (`asteroid_deflection`)
![Asteroid Deflection Workflow](results/workflow_asteroid_deflection.svg)

---

## Repository Structure

```text
.
├── docs/
│   └── EIACD Project - Asteroid Hazard Agent (1).pdf
├── project tools.knar                  # Exported KNIME workflow archive (5 workflows)
├── scripts/
│   └── asteroid_deflection.py          # Extracted Python Script node for kinetic deflection
├── results/
│   ├── workflow_planetary_defense_agent.svg
│   ├── workflow_asteroid_predictor.svg
│   ├── workflow_asteroid_confidence.svg
│   ├── workflow_asteroid_lookup.svg
│   └── workflow_asteroid_deflection.svg
├── .gitignore
└── README.md
```

---

## Setup Instructions

1. **Import KNIME Workflows:**
   - Open **KNIME Analytics Platform** (5.x with KNIME Python Integration & AI/LLM extensions).
   - Import `project tools.knar` via **File -> Import KNIME Workflow...**.
2. **Configure Data & Model Paths:**
   - Update the local file paths in `CSV Reader` (`nasa.csv`) and `Model Reader` / `Model Writer` (`project.model`) to match your local environment.
   - Run `Planetary Defense Agent` first to train and save `project.model`.
3. **Configure API Credentials:**
   - In the main agent workflow, configure **Credentials Configuration** with your **Groq / OpenAI** API key (never commit API keys to version control).
4. **Run Queries:**
   - Provide a natural-language asteroid description to the **Agent Prompter** (e.g., absolute magnitude and minimum orbit intersection distance) and inspect the classification, confidence score, and deflection recommendation.

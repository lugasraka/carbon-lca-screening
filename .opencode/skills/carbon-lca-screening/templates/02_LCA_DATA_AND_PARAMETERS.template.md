# {{PROJECT_NAME}} — LCA data and parameters

**Status:** Working data companion  
**Date:** {{DATE}}  
**Source of truth:** `model/model_inputs.json` and the calculation trail in this document  
**Brief version:** `03_LCA_DATA_AND_PARAMETERS_BRIEF.md`  
**Confidentiality:** {{CONFIDENTIALITY}}

This file covers data gathering, parameters and the calculation trail:

1. Data-collection checklist by stage.
2. Emission factor library with exact source links and verification notes.
3. Life cycle inventory flow and calculation walkthrough for the stages.

## 1. Data-collection checklist

| Stage | Parameter to collect | Current value / default | Unit | Status | Model reference | What to ask for / note |
|---|---|---|---|---|---|---|
| {{STAGE}} | {{PARAMETER}} | {{VALUE}} | {{UNIT}} | {{STATUS}} | {{MODEL_REF}} | {{NOTE}} |

## 2. Emission factor library

### 2.1 Published factors and conversions

| Ref | Parameter | Value | Unit | Exact source and location | Evidence | Used for / note |
|---|---|---:|---|---|---|---|
| {{REF}} | {{PARAMETER}} | {{VALUE}} | {{UNIT}} | [{{SOURCE}}]({{URL}}) {{LOCATION}} | {{EVIDENCE}} | {{NOTE}} |

### 2.2 Fuel selectors and switches

| Ref | Parameter | Value | Unit | Exact source and location | Evidence | Used for / note |
|---|---|---:|---|---|---|---|
| {{REF}} | {{PARAMETER}} | {{VALUE}} | {{UNIT}} | {{SOURCE}} | {{EVIDENCE}} | {{NOTE}} |

### 2.3 Placeholders and ranges

| Ref | Parameter | Value | Unit | Source and location | Evidence | Used for / note |
|---|---|---:|---|---|---|---|
| {{REF}} | {{PARAMETER}} | {{VALUE}} | {{UNIT}} | {{SOURCE}} | Placeholder | {{NOTE}} |

### 2.4 Source verification notes

{{SOURCE_VERIFICATION_NOTES}}

## 3. Life cycle inventory flow and calculation walkthrough

### 3.1 Process flow at a glance

{{PROCESS_FLOW}}

### 3.2 Fixed conversion numbers

{{CONVERSIONS}}

### 3.3 Stage calculations

{{STAGE_CALCULATIONS}}

### 3.4 Roll-up by stage

{{ROLLUP_TABLE}}

### 3.5 Low and high ranges

{{RANGE_TABLE}}

{{RANGE_DRIVERS}}

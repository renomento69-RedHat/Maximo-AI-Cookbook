# Chapter 2: Failure Code Recommendation

## Status

✅ Complete

---

## Overview

One of the most underutilized features in IBM Maximo is Failure Reporting.

Many organizations invest significant effort designing:

- Problem Codes
- Cause Codes
- Remedy Codes
- Failure Hierarchies

yet collect little useful failure information because users either skip Failure Reporting entirely or apply codes inconsistently.

This chapter evaluated whether Artificial Intelligence can assist users by recommending Failure Codes from existing Maximo hierarchies while preserving human review and approval.

Unlike Chapter 1, which focused on text generation, Chapter 2 focused on classification.

---

## Business Problem

Maximo's Failure Reporting capability supports:

- Reliability analysis
- Root cause analysis
- Asset performance improvement
- Maintenance planning
- Lifecycle decision making

When failure information is consistently captured, organizations can answer questions such as:

- What are the most common equipment failures?
- Which assets experience recurring failures?
- What causes are responsible for downtime?
- Which corrective actions are most common?
- Where should reliability improvement efforts be focused?

Unfortunately, many organizations experience one or more of the following problems:

- Failure Codes are not populated
- Incorrect Failure Codes are selected
- Inconsistent coding practices exist
- Technicians do not understand the hierarchy
- Coding is viewed as administrative overhead
- Users default to generic codes such as OTHER

As a result, maintenance history becomes difficult to analyze and reliability initiatives lose effectiveness.

---

## Why This Happens

Most maintenance personnel focus on:

- Diagnosing problems
- Repairing equipment
- Restoring production

By the time the repair is complete, users often want to close the work order and move on to the next task.

Failure Reporting becomes an administrative activity rather than a maintenance activity.

The challenge is not collecting maintenance information.

The challenge is classifying maintenance information consistently.

---

## Objective

Determine whether AI can:

- Interpret maintenance notes
- Recommend appropriate Failure Codes
- Improve classification consistency
- Reduce administrative effort

while maintaining human review and approval.

---

## Solution

A local AI classification workflow was developed using:

- Python
- Ollama
- Llama 3
- Prompt engineering
- Failure hierarchy constraints
- Few-shot examples

The solution acts as a classification assistant.

Workflow:

```text
Technician Notes
         ↓
AI Classification
         ↓
Recommended Problem Code
         ↓
Recommended Cause Code
         ↓
Recommended Remedy Code
         ↓
User Review
         ↓
Maximo Failure Report
```

The objective was not automation.

The objective was reducing effort while improving consistency.

---

## Example

### Input

```text
Pump leaking from mechanical seal.
Seal replaced.
Leak stopped.
```

### Recommendation

```text
Problem: LEAK
Cause: SEAL_FAILURE
Remedy: REPLACED
```

---

## Evaluation Methodology

Five representative maintenance scenarios were selected covering:

- Mechanical failures
- Electrical conditions
- Startup failures
- Preventive maintenance
- Event-based failures

Each scenario included:

- Technician notes
- Expected classifications
- AI recommendations
- Objective scoring

Scoring was based on:

```text
Correct Problem Code: 1 Point
Correct Cause Code:   1 Point
Correct Remedy Code:  1 Point
```

Maximum possible score:

```text
15 Points
```

---

## Results

| Test Case | Scenario | Score |
|------------|------------|--------|
| TC-001 | Pump Seal Leak | 3 / 3 |
| TC-002 | Motor Overload Trip | 3 / 3 |
| TC-003 | Generator Startup Issue | 3 / 3 |
| TC-004 | Routine Bearing PM | 3 / 3 |
| TC-005 | Electrical Current Issue | 3 / 3 |

### Total Score

```text
15 / 15
```

### Accuracy

```text
100%
```

### Published Success Criterion

```text
80%
```

### Result

✅ Exceeded Success Criteria

---

## Key Findings

### Finding 1

Classification tasks performed significantly better than narrative generation tasks.

Unlike Chapter 1, the model was not required to create new content. It only needed to select classifications from a predefined hierarchy.

This dramatically reduced hallucination risk.

---

### Finding 2

Explicit hierarchies improved consistency.

Providing Problem, Cause, and Remedy code lists constrained the model and reduced ambiguity.

---

### Finding 3

UNKNOWN is an important classification.

One scenario intentionally tested whether the model would invent a cause.

Input:

```text
Generator would not start.
Battery connections cleaned.
Started okay.
```

Expected:

```text
Cause: UNKNOWN
```

The model selected UNKNOWN correctly rather than inferring a cause that was not supported by the technician notes.

---

### Finding 4

Classification is easier to evaluate than content generation.

Expected outcomes can be defined before testing begins, making results objective, repeatable, and easy to score.

---

## Strengths

- Simple implementation
- Excellent classification accuracy
- Minimal hallucination risk
- Easy evaluation process
- Direct business value
- Easy integration with Maximo workflows

---

## Weaknesses

Output formatting was not perfectly controlled.

Some responses included explanatory text in addition to the requested classification output.

This did not affect classification accuracy but indicates that formatting controls could be strengthened in future iterations.

---

## Business Value Assessment

The solution demonstrated a practical method for improving Failure Reporting while reducing classification effort.

Benefits include:

- Improved Failure Reporting consistency
- Reduced user effort
- Better maintenance history
- Improved reliability analysis
- Greater adoption of Failure Reporting features

The recommended workflow remains:

```text
Maintenance Notes
         ↓
AI Recommendation
         ↓
User Review
         ↓
Maximo Failure Report
```

Human review remains part of the process.

---

## Success Criteria Review

| Success Criterion | Result |
|------------|------------|
| Problem Code Accuracy ≥ 80% | ✅ |
| Cause Code Accuracy ≥ 75% | ✅ |
| Remedy Code Accuracy ≥ 75% | ✅ |
| Consistent Classification | ✅ |
| Reduced User Effort | ✅ |
| Business Value Demonstrated | ✅ |

---

## Final Assessment

### Technical Success

✅ Successful

### Classification Accuracy

✅ Successful

### Business Value

✅ Demonstrated

### Hallucination Control

✅ Successful

### Production Readiness

✅ Suitable for Pilot Use With Human Review

---

## Conclusion

Chapter 2 successfully demonstrated that AI can recommend Failure Codes from maintenance work-order notes with a high degree of accuracy.

The solution achieved a score of 15 out of 15 and exceeded all published success criteria.

Compared to Chapter 1, classification-based AI solutions proved easier to control, easier to evaluate, and less vulnerable to hallucination.

The results suggest that AI-assisted Failure Reporting represents a practical, low-risk use case capable of improving data quality while reducing administrative effort.

Chapter 2 is complete.
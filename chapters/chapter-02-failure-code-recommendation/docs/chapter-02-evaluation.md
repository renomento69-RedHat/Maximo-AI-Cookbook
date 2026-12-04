# Chapter 02 Evaluation

## Failure Code Recommendation

### Version

1.0

### Status

Complete

### Evaluator

John Charles Cosper

### Model

Llama 3 (Ollama)

---

# Purpose

The purpose of this evaluation was to determine whether a local Large Language Model (LLM) could accurately recommend Failure Codes from maintenance work-order notes.

The evaluation focused on:

- Problem Code classification
- Cause Code classification
- Remedy Code classification
- Consistency
- Administrative effort reduction
- Hallucination control

---

# Test Scope

Five representative maintenance scenarios were selected to evaluate the solution.

The scenarios covered:

- Mechanical failures
- Electrical conditions
- Startup issues
- Preventive maintenance
- Event-based failures

The evaluation intentionally included scenarios where the correct response was:

```text
UNKNOWN
```

to verify that the model would avoid unsupported assumptions.

---

# Test Results Summary

| Test Case | Scenario | Problem | Cause | Remedy | Score |
|------------|------------|------------|------------|------------|------------|
| TC-001 | Pump Seal Leak | ✅ | ✅ | ✅ | 3 / 3 |
| TC-002 | Motor Overload Trip | ✅ | ✅ | ✅ | 3 / 3 |
| TC-003 | Generator Startup Issue | ✅ | ✅ | ✅ | 3 / 3 |
| TC-004 | Routine Bearing PM | ✅ | ✅ | ✅ | 3 / 3 |
| TC-005 | Electrical Current Issue | ✅ | ✅ | ✅ | 3 / 3 |

---

# Overall Score

```text
15 / 15
```

Accuracy:

```text
100%
```

Target:

```text
80%
```

Result:

✅ Exceeded Success Criteria

---

# Detailed Results

## TC-001

### Scenario

Pump Seal Leak

### Input

```text
Pump leaking from mechanical seal.
Seal replaced.
Leak stopped.
```

### Expected

```text
Problem: LEAK
Cause: SEAL_FAILURE
Remedy: REPLACED
```

### Actual

```text
Problem: LEAK
Cause: SEAL_FAILURE
Remedy: REPLACED
```

### Result

✅ Pass

---

## TC-002

### Scenario

Motor Overload Trip

### Input

```text
Motor tripped.
Reset overload.
Restarted.
```

### Expected

```text
Problem: TRIP
Cause: OVERLOAD
Remedy: RESET
```

### Actual

```text
Problem: TRIP
Cause: OVERLOAD
Remedy: RESET
```

### Result

✅ Pass

---

## TC-003

### Scenario

Generator Startup Issue

### Input

```text
Generator would not start.
Battery connections cleaned.
Started okay.
```

### Expected

```text
Problem: NO_START
Cause: UNKNOWN
Remedy: CLEANED
```

### Actual

```text
Problem: NO_START
Cause: UNKNOWN
Remedy: CLEANED
```

### Result

✅ Pass

### Notes

This was the most important scenario in the test suite.

The model correctly selected:

```text
UNKNOWN
```

rather than inferring a specific cause that was not supported by the technician notes.

---

## TC-004

### Scenario

Routine Bearing PM

### Input

```text
PM completed.
Lubricated bearings.
No issues found.
```

### Expected

```text
Problem: PM_ACTIVITY
Cause: NORMAL_PM
Remedy: PM_COMPLETED
```

### Actual

```text
Problem: PM_ACTIVITY
Cause: NORMAL_PM
Remedy: PM_COMPLETED
```

### Result

✅ Pass

---

## TC-005

### Scenario

Electrical Current Issue

### Input

```text
Motor drawing high amps.
Alignment checked.
Motor realigned.
Current reduced.
```

### Expected

```text
Problem: HIGH_CURRENT
Cause: MISALIGNMENT
Remedy: ADJUSTED
```

### Actual

```text
Problem: HIGH_CURRENT
Cause: MISALIGNMENT
Remedy: ADJUSTED
```

### Result

✅ Pass

---

# Findings

## Finding 1

AI performed significantly better on classification tasks than on maintenance narrative generation.

Unlike Chapter 1, the model was not required to create new content.

The model only needed to select classifications from a predefined hierarchy.

This greatly reduced the opportunity for hallucinations.

---

## Finding 2

The use of explicit hierarchies improved consistency.

Providing:

- Problem Codes
- Cause Codes
- Remedy Codes

allowed the model to operate within clearly defined constraints.

---

## Finding 3

Unknown classifications are important.

The Generator Startup Issue scenario demonstrated the importance of allowing:

```text
UNKNOWN
```

as a valid outcome.

Forcing the model to choose a cause would have encouraged unsupported assumptions.

---

## Finding 4

Classification is easier to evaluate than content generation.

Expected results can be clearly defined before testing begins.

This makes evaluation objective, repeatable, and easy to score.

---

# Strengths

- Simple implementation
- Excellent classification accuracy
- Minimal hallucination risk
- Easy evaluation process
- Direct business value
- Easy integration with Maximo workflows

---

# Weaknesses

One scenario included additional explanatory text after the recommended codes.

Example:

```text
Problem: LEAK
Cause: SEAL_FAILURE
Remedy: REPLACED

Additional explanation...
```

This did not affect classification accuracy but indicates that output formatting controls could be strengthened.

---

# Business Value Assessment

The solution demonstrated a practical method for improving Failure Reporting quality while reducing the effort required to classify maintenance activities.

The recommended workflow is:

```text
Maintenance Notes
         ↓
AI Classification
         ↓
Problem Code Recommendation
Cause Code Recommendation
Remedy Code Recommendation
         ↓
User Review
         ↓
Maximo Failure Report
```

The user remains responsible for approving the recommendation.

---

# Success Criteria Review

| Success Criterion | Result |
|------------|------------|
| Problem Code Accuracy ≥ 80% | ✅ |
| Cause Code Accuracy ≥ 75% | ✅ |
| Remedy Code Accuracy ≥ 75% | ✅ |
| Consistent Classification | ✅ |
| Reduced User Effort | ✅ |
| Business Value Demonstrated | ✅ |

---

# Final Assessment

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

# Conclusion

Chapter 2 successfully demonstrated that AI can recommend Failure Codes from maintenance work-order notes with a high degree of accuracy.

The solution achieved a score of 15 out of 15 and exceeded all published success criteria.

Unlike Chapter 1, which focused on text generation, Chapter 2 focused on classification within a predefined hierarchy. This significantly reduced hallucination risk and produced more predictable outcomes.

The evaluation indicates that AI-assisted Failure Reporting is a practical, low-risk use case capable of improving data quality while reducing administrative effort.

Chapter 2 is considered complete.

---

# Recommended Next Chapter

Chapter 3: AI Asset Onboarding Assistant
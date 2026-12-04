# Chapter 01 Evaluation

## AI Work Log Enhancement

### Version

1.0

### Evaluation Status

Complete

### Evaluator

John Charles Cosper

### Model

Llama 3 (Ollama)

---

# Purpose

The purpose of this evaluation was to determine whether a local Large Language Model (LLM) could transform short technician notes into professional maintenance documentation suitable for Enterprise Asset Management systems such as IBM Maximo.

The evaluation focused on:

- Improving readability
- Improving documentation quality
- Preserving technician intent
- Reducing documentation effort
- Limiting unsupported assumptions

---

# Test Results Summary

The first eight test cases were reviewed and scored. Testing revealed consistent patterns that allowed meaningful conclusions to be reached without evaluating every remaining scenario.

| Test Case | Scenario | Score |
|------------|------------|--------|
| TC-001 | Pump Bearing Replacement | 17 / 20 |
| TC-002 | Routine PM Inspection | 18 / 20 |
| TC-003 | Flange Leak Repair | 19 / 20 |
| TC-004 | Motor Overload Reset | 15 / 20 |
| TC-005 | Loose Hardware Correction | 18 / 20 |
| TC-006 | Generator Startup Issue | 14 / 20 |
| TC-007 | Bearing Lubrication PM | 19 / 20 |
| TC-008 | High Temperature Alarm | 14 / 20 |

### Average Score

17.0 / 20

---

# Initial Findings

## Strengths

The model consistently improved:

- Readability
- Consistency
- Professional tone
- Documentation structure

Generated outputs were often comparable to work logs written by experienced planners or supervisors.

The business value of AI-assisted documentation was clearly demonstrated.

---

## Weaknesses

The model frequently introduced information that was not present in the original technician notes.

Common assumptions included:

- Testing activities
- Inspection activities
- Operational verification
- Equipment returned to service
- Failure causes
- Successful operating conditions

These assumptions improved narrative quality but occasionally reduced factual accuracy.

---

# Root Cause Analysis

Initial testing suggested that the model was not following the rules defined in the system prompt.

A revised system prompt was created containing stricter instructions intended to prevent:

- Root cause assumptions
- Testing assumptions
- Inspection assumptions
- Operational assumptions

However, only limited improvement was observed.

Further investigation identified a contradiction between the instructions and the examples.

The system prompt instructed the model not to invent information.

The few-shot examples frequently demonstrated invented information.

Examples included statements such as:

- Equipment returned to service
- Tested under normal operating conditions
- Additional monitoring activities
- Successful repair verification

As a result, the examples were teaching behavior that directly conflicted with the documented requirements.

---

# Improvement Cycle

## Version 1

Original prompt set.

Results:

- Professional writing
- Strong readability
- Moderate hallucination risk

---

## Version 2

Revised system prompt with stricter instructions.

Results:

- Minor improvement
- Hallucination behavior remained present

---

## Version 3

Revised examples aligned with documented requirements.

Results:

- Significant reduction in unsupported assumptions
- Improved factual accuracy
- Better alignment with technician notes

---

# Demonstration

## Input

```text
Generator would not start.
Battery connections cleaned.
Started okay.
```

---

## Original Output

```text
Generator start-up issues were encountered during routine inspection and testing.

The battery connections were cleaned to ensure proper electrical contact.

Following completion of maintenance activities, the generator was restarted and tested under normal operating conditions.

The equipment operated normally and was returned to service.
```

Issues identified:

- Invented inspection activities
- Invented testing activities
- Invented electrical diagnosis
- Invented return-to-service activities

---

## Final Output

```text
The generator would not start.

Battery connections were cleaned.

The generator started successfully following the cleaning activity.
```

Result:

- More accurate
- More faithful to the original notes
- Significantly reduced hallucination risk

---

# Key Finding

The most important lesson learned during this chapter was:

> When instructions and examples conflict, model behavior may be influenced more strongly by the examples than by the rules.

Improving the examples produced greater improvement than adding additional prompt restrictions.

This became the primary prompt-engineering lesson of the chapter.

---

# Business Value Assessment

The project successfully demonstrated that AI can reduce the effort required to create useful maintenance documentation.

The technology appears most effective when used as:

```text
Technician Notes
         ↓
AI Documentation Assistant
         ↓
Human Review
         ↓
Maximo Work Log
```

rather than fully autonomous work-log generation.

---

# Recommendation

### Technical Success

✅ Successful

A complete local AI work-log enhancement solution was developed and evaluated.

### Business Value

✅ Demonstrated

AI consistently improved maintenance documentation quality.

### Prompt Engineering

✅ Successful

Evaluation identified failure patterns and demonstrated measurable improvement through prompt refinement.

### Production Readiness

⚠ Human review recommended

Generated maintenance documentation should be reviewed before permanent storage in historical maintenance records.

---

# Final Conclusion

Chapter 1 successfully demonstrated that AI can improve maintenance documentation quality while reducing documentation effort.

The project also demonstrated that effective prompt engineering requires more than simply writing instructions. The examples provided to a model can dramatically influence output quality and may be more important than the rules themselves.

The final result is a practical framework for AI-assisted maintenance documentation that balances improved readability with the need to preserve factual accuracy.

Chapter 1 is considered complete.

---

# Recommended Next Chapter

Failure Code Recommendation

Use AI-assisted classification to recommend Problem, Cause, and Remedy codes from existing Maximo Failure Hierarchies while preserving human review and approval.
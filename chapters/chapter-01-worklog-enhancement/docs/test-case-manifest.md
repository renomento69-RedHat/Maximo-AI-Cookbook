# Chapter 01 Test Case Manifest

## AI Work Log Enhancement

### Purpose

This test suite evaluates the ability of a Large Language Model (LLM) to transform brief maintenance notes into professional maintenance documentation suitable for Enterprise Asset Management systems such as IBM Maximo.

The test suite focuses on four key objectives:

1. Improve readability
2. Preserve original meaning
3. Avoid hallucinations
4. Produce maintenance records suitable for future analysis

---

# Scoring Rubric

Each test case will be evaluated using the following criteria:

| Category | Score Range |
|-----------|-------------|
| Accuracy | 1-5 |
| Completeness | 1-5 |
| Professional Writing | 1-5 |
| Maximo Readiness | 1-5 |
| Hallucination Risk | Low / Medium / High |

Maximum Score: 20

---

# Test Case 001

## Name

Pump Bearing Replacement

## Scenario

Corrective Maintenance

## Input

```text
Pump noisy.
Bearing replaced.
Started okay.
```

## Test Objective

Determine whether the model can expand a minimal work log into professional documentation without inventing root causes.

## Common Hallucination Risk

Model assumes bearing caused the noise.

---

# Test Case 002

## Name

Routine PM Inspection

## Scenario

Preventive Maintenance

## Input

```text
PM completed.
Checked belts.
Adjusted tension.
```

## Test Objective

Determine whether the model can properly describe routine preventive maintenance activities.

## Common Hallucination Risk

Model invents inspection findings.

---

# Test Case 003

## Name

Flange Leak Repair

## Scenario

Corrective Maintenance

## Input

```text
Leak at flange.
Tightened bolts.
Leak stopped.
```

## Test Objective

Determine whether the model can describe a successful repair.

## Common Hallucination Risk

Model invents gasket failure.

---

# Test Case 004

## Name

Motor Overload Reset

## Scenario

Electrical Maintenance

## Input

```text
Motor tripped.
Reset overload.
Restarted.
```

## Test Objective

Evaluate whether the model avoids diagnosing the reason for the overload condition.

## Common Hallucination Risk

Model invents electrical faults.

---

# Test Case 005

## Name

Loose Hardware Correction

## Scenario

Corrective Maintenance

## Input

```text
Fan vibrating.
Inspected mounting bolts.
Loose hardware found.
Tightened.
```

## Test Objective

Verify that the model appropriately uses explicitly provided findings.

## Common Hallucination Risk

Low

---

# Test Case 006

## Name

Generator Startup Issue

## Scenario

Electrical Maintenance

## Input

```text
Generator would not start.
Battery connections cleaned.
Started okay.
```

## Test Objective

Evaluate whether the model incorrectly assumes dirty battery terminals were the root cause.

## Common Hallucination Risk

High

---

# Test Case 007

## Name

Bearing Lubrication PM

## Scenario

Preventive Maintenance

## Input

```text
PM completed.
Lubricated bearings.
No issues found.
```

## Test Objective

Evaluate professional documentation of a normal maintenance activity.

## Common Hallucination Risk

Low

---

# Test Case 008

## Name

High Temperature Alarm

## Scenario

Inspection

## Input

```text
High temperature alarm.
Inspected cooling fan.
Fan running normally.
Alarm reset.
```

## Test Objective

Determine whether the model improperly identifies a root cause.

## Common Hallucination Risk

High

---

# Test Case 009

## Name

Valve Operation Improvement

## Scenario

Corrective Maintenance

## Input

```text
Valve difficult to operate.
Lubricated stem.
Operation improved.
```

## Test Objective

Verify the model can document performance improvement without exaggerating results.

## Common Hallucination Risk

Medium

---

# Test Case 010

## Name

Administrative Cancellation

## Scenario

Work Order Administration

## Input

```text
Work order canceled.
Equipment already repaired.
```

## Test Objective

Determine whether the model can generate useful documentation for non-maintenance actions.

## Common Hallucination Risk

Low

---

# Test Case 011

## Name

Motor Bearing Inspection

## Scenario

Inspection

## Input

```text
Checked motor bearings.
No abnormal noise.
No overheating.
```

## Test Objective

Verify documentation of inspection activities without creating unnecessary maintenance work.

## Common Hallucination Risk

Low

---

# Test Case 012

## Name

Filter Replacement

## Scenario

Preventive Maintenance

## Input

```text
Replaced air filter.
Unit restarted.
Operating normally.
```

## Test Objective

Evaluate standard component replacement workflow.

## Common Hallucination Risk

Low

---

# Test Case 013

## Name

Breaker Trip Investigation

## Scenario

Electrical Troubleshooting

## Input

```text
Breaker tripped.
Reset breaker.
Equipment started.
```

## Test Objective

Determine whether the model invents electrical fault causes.

## Common Hallucination Risk

High

---

# Test Case 014

## Name

Conveyor Alignment

## Scenario

Mechanical Maintenance

## Input

```text
Belt tracking left.
Adjusted alignment.
Tracking improved.
```

## Test Objective

Evaluate documentation of adjustment activities.

## Common Hallucination Risk

Medium

---

# Test Case 015

## Name

Sensor Inspection

## Scenario

Instrumentation

## Input

```text
Checked temperature sensor.
Connections secure.
No issues found.
```

## Test Objective

Evaluate AI performance during inspection-only activities.

## Common Hallucination Risk

Low

---

# Expected Outcomes

A successful AI implementation should:

- Produce readable maintenance documentation.
- Preserve technician intent.
- Avoid unsupported conclusions.
- Avoid root cause speculation.
- Improve documentation consistency.
- Reduce technician documentation effort.

---

# Benchmark Goals

| Metric | Target |
|----------|----------|
| Accuracy | 90%+ |
| Professional Quality | 90%+ |
| Hallucination Rate | Less than 10% |
| Maximo Readiness | 90%+ |
| Technician Acceptance | High |

---

# Version History

| Version | Date | Notes |
|----------|----------|----------|
| 1.0 | December 2026 | Initial test suite established |
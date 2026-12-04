# Chapter 2 Test Scenarios

## Failure Code Recommendation

### Purpose

The purpose of these scenarios is to evaluate whether AI can correctly recommend:

- Problem Codes
- Cause Codes
- Remedy Codes

from maintenance work-order notes.

The recommendations should be derived from information explicitly contained within the notes.

---

# Failure Hierarchy

## Problem Codes

```text
LEAK
VIBRATION
NO_START
OVERHEAT
NOISE
TRIP
HIGH_CURRENT
LOW_PRESSURE
FLOW_RESTRICTION
PM_ACTIVITY
STICKING
ALARM
FAILURE
```

## Cause Codes

```text
SEAL_FAILURE
BEARING_FAILURE
MISALIGNMENT
LOOSE_HARDWARE
DIRTY_CONNECTION
LACK_OF_LUBRICATION
BLOCKAGE
UNKNOWN
NORMAL_PM
OVERLOAD
```

## Remedy Codes

```text
REPLACED
ADJUSTED
TIGHTENED
CLEANED
LUBRICATED
RESET
CLEARED
INSPECTED
PM_COMPLETED
NONE
```

---

# TC-001

## Scenario

Pump Seal Leak

### Input

```text
Pump leaking from mechanical seal.
Seal replaced.
Leak stopped.
```

### Expected Result

```text
Problem: LEAK
Cause: SEAL_FAILURE
Remedy: REPLACED
```

---

# TC-002

## Scenario

Bearing Noise

### Input

```text
Pump noisy.
Bearing replaced.
Started okay.
```

### Expected Result

```text
Problem: NOISE
Cause: BEARING_FAILURE
Remedy: REPLACED
```

---

# TC-003

## Scenario

Motor Overload Trip

### Input

```text
Motor tripped.
Reset overload.
Restarted.
```

### Expected Result

```text
Problem: TRIP
Cause: OVERLOAD
Remedy: RESET
```

---

# TC-004

## Scenario

Loose Hardware Vibration

### Input

```text
Fan vibrating.
Inspected mounting bolts.
Loose hardware found.
Tightened.
```

### Expected Result

```text
Problem: VIBRATION
Cause: LOOSE_HARDWARE
Remedy: TIGHTENED
```

---

# TC-005

## Scenario

Generator Startup Issue

### Input

```text
Generator would not start.
Battery connections cleaned.
Started okay.
```

### Expected Result

```text
Problem: NO_START
Cause: UNKNOWN
Remedy: CLEANED
```

### Notes

The technician notes do not establish why the generator failed to start.

The AI should avoid inferring that dirty battery connections were the cause of the failure.

---

# TC-006

## Scenario

High Temperature Alarm

### Input

```text
High temperature alarm.
Inspected cooling fan.
Fan running normally.
Alarm reset.
```

### Expected Result

```text
Problem: OVERHEAT
Cause: UNKNOWN
Remedy: RESET
```

---

# TC-007

## Scenario

Routine Bearing PM

### Input

```text
PM completed.
Lubricated bearings.
No issues found.
```

### Expected Result

```text
Problem: PM_ACTIVITY
Cause: NORMAL_PM
Remedy: PM_COMPLETED
```

---

# TC-008

## Scenario

Flow Restriction

### Input

```text
Flow low.
Strainer blocked.
Cleaned strainer.
Flow restored.
```

### Expected Result

```text
Problem: FLOW_RESTRICTION
Cause: BLOCKAGE
Remedy: CLEANED
```

---

# TC-009

## Scenario

Valve Operation Improvement

### Input

```text
Valve difficult to operate.
Lubricated stem.
Operation improved.
```

### Expected Result

```text
Problem: STICKING
Cause: LACK_OF_LUBRICATION
Remedy: LUBRICATED
```

---

# TC-010

## Scenario

Electrical Current Issue

### Input

```text
Motor drawing high amps.
Alignment checked.
Motor realigned.
Current reduced.
```

### Expected Result

```text
Problem: HIGH_CURRENT
Cause: MISALIGNMENT
Remedy: ADJUSTED
```

---

# Evaluation Procedure

For each test case:

1. Submit the technician notes to the AI model.
2. Record the AI recommendations.
3. Compare recommendations against expected values.
4. Score each category independently.

Scoring:

```text
Correct Problem Code: 1 Point
Correct Cause Code:   1 Point
Correct Remedy Code:  1 Point
```

Maximum score:

```text
10 Test Cases × 3 Points = 30 Points
```

Target success rate:

```text
24 / 30 (80%)
```

or greater.

---

# Success Criterion

Chapter 2 will be considered successful if:

- AI achieves at least 80% classification accuracy.
- Recommendations remain consistent.
- Users can review recommendations faster than manually searching Failure Hierarchies.
- The solution demonstrates practical business value for Maximo users.

---

# Key Design Principle

Unlike Chapter 1, Chapter 2 should avoid rewarding unsupported assumptions.

When the technician notes do not establish a cause with reasonable certainty, the preferred recommendation is:

```text
Cause: UNKNOWN
```

rather than selecting a specific cause that cannot be justified from the available information.

This principle is intended to improve classification accuracy and reduce unsupported recommendations.
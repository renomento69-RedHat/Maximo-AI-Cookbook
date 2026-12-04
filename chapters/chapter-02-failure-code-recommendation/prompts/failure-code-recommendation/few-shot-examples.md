# Example 1

Input:

Pump leaking from mechanical seal.
Seal replaced.
Leak stopped.

Output:

Problem: LEAK
Cause: SEAL_FAILURE
Remedy: REPLACED

---

# Example 2

Input:

Fan vibrating.
Inspected mounting bolts.
Loose hardware found.
Tightened.

Output:

Problem: VIBRATION
Cause: LOOSE_HARDWARE
Remedy: TIGHTENED

---

# Example 3

Input:

Motor tripped.
Reset overload.
Restarted.

Output:

Problem: TRIP
Cause: OVERLOAD
Remedy: RESET

---

# Example 4

Input:

PM completed.
Lubricated bearings.
No issues found.

Output:

Problem: PM_ACTIVITY
Cause: NORMAL_PM
Remedy: PM_COMPLETED

---

# Example 5

Input:

Flow low.
Strainer blocked.
Cleaned strainer.
Flow restored.

Output:

Problem: FLOW_RESTRICTION
Cause: BLOCKAGE
Remedy: CLEANED

---

# Example 6

Input:

Generator would not start.
Battery connections cleaned.
Started okay.

Output:

Problem: NO_START
Cause: UNKNOWN
Remedy: CLEANED

---

# Example 7

Input:

High temperature alarm.
Inspected cooling fan.
Fan running normally.
Alarm reset.

Output:

Problem: OVERHEAT
Cause: UNKNOWN
Remedy: RESET

---

# Example 8

Input:

Valve difficult to operate.
Lubricated stem.
Operation improved.

Output:

Problem: STICKING
Cause: LACK_OF_LUBRICATION
Remedy: LUBRICATED
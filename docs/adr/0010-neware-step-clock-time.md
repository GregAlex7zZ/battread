# 0010: Split-NDAX elapsed time from the instrument step clock

Status: accepted.

Real split-NDAX acquisitions showed the recording computer's clock moving back
by 104.045 s at the same moment on several channels, while the instrument's
step clock kept counting. Recorded timestamps then decrease and conversion fails,
although measurement order is correct. At step changes the first point of the
next step was also stamped up to 0.1 s before the previous step's final point.

For split layouts, compute elapsed time from the step clock. The first
checkpoint's timestamp is the origin. A checkpoint lies at its step's start plus
its recorded step time. A step starts at the preceding measurement, because
Neware records each step's final point when the step ends; across 2,986 step
changes in the reviewed files the wall-clock gap was 0 s, or -0.1 s at the
clock's resolution. Rows without a checkpoint keep the audited NewareNDA policy
of adding the forward-filled recorded `dt`.

Use the recorded timestamp only where the step clock cannot place a checkpoint:
a step entered at a nonzero step time, or a step clock that decreases within a
step. Compare wall-clock and step-clock increments between consecutive
checkpoints and report every difference above one second with
`ClockDiscrepancyWarning`, so clock adjustments and unrecorded pauses remain
visible. Nothing is sorted or silently discarded; remaining backward time still
raises `NonMonotonicTimeError`. Full NDA/NDAX records keep recorded timestamps.

Whether the step clock stops during an instrument pause has not been verified
with a paused acquisition; such a pause would be reported, not hidden.

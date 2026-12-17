# Neware

The current maintainer workflow uses CSV autoexports. NDA/NDAX adapters are
experimental, with limited real-fixture coverage and synthetic tests for some
layouts. Wider validation against complete acquisitions and manufacturer
exports is deferred to future versions, tracked in the root `TODO.md` checklist.
Existing tests and conservative error behavior remain in place.

Neware CSV exports use the generic streaming reader without an optional backend.
CSV exports containing both Time and Total Time select Total Time automatically,
using the general CSV policy. Step Type can be missing or unnamed; a vendor
signature is not needed for this paired-clock preference. Explicit units are
respected; bare paired Total Time means seconds. The rejected step clock and
selected total clock are explained in `inspect()`. Clock values become elapsed
float64 seconds starting at zero. Explicit mappings retain precedence, while
duplicate total clocks and unrelated ambiguities still require a choice.

Install `pip install "battread[neware]"` for NDA and NDAX support.
The isolated adapter uses NewareNDA 2026.6.11 (BSD-3-Clause) record decoders.
The audited version is pinned because its low-level interfaces are private.

NDA layouts 29 and 130 (88-byte BTS9 and 56-byte BTS9.1 records), full NDC
layouts 2 and 5, and split NDC layouts 11, 14, 16 and 17 are recognized.
Other layouts and unknown framing fail explicitly. Support is limited to
these profiles; recognition of a version does not guarantee every hardware
variant is compatible.

Both readers stream measurements. Split NDAX first scans the primary stream
and retains a timestamp checkpoint dictionary, so memory grows with checkpoint
count. It performs a second primary pass to distinguish trailing reserved
zero padding from measurements. Interior zero voltage/current rows are kept.
Split-NDAX inspection also scans primary blocks and timestamp metadata to
validate this profile; it is not a bounded text-header inspection.

Full NDA/NDAX records use recorded timestamps. Second-resolution timestamps
remain second-resolution; duplicate times are preserved.

Split NDAX layouts take elapsed time from the instrument's step clock, because
the recording computer's clock can be adjusted during a test. The first
checkpoint's timestamp is the origin. A checkpoint's elapsed time is its step's
start plus the recorded step time; a step starts at the preceding measurement,
because Neware records each step's final point when the step ends. Rows without
a checkpoint add the forward-filled recorded `dt`, as in the audited NewareNDA
policy. `InterpolatedTimeWarning` reports the reconstructed count. The recorded
timestamp is used only where the step clock cannot place a checkpoint: a step
entered at a nonzero step time, or a step clock that decreases within a step.
Consecutive checkpoints whose wall-clock and step-clock increments differ by
more than one second are counted and reported with `ClockDiscrepancyWarning`,
including the largest signed difference. A computer clock adjustment or an
unrecorded pause appears this way. See
[the decision record](../adr/0010-neware-step-clock-time.md).
Conflicting checkpoints for one measurement index fail. No sorting, scientific
row deduplication, capacity/energy interpolation, or cycle analysis is performed.
Measured current retains its sign. Capacity reconstruction is not inferred
from Neware's step-dependent capacity fields.

`read()`, `iter_read()` and `convert()` accept `reorder_time=True` for an
explicit, limited repair policy. It stably swaps complete adjacent measurements
when both have finite recorded timestamps and the second timestamp is earlier.
Timestamp, current and voltage move together. The implementation buffers at most
two records and emits `ReorderedTimeWarning` with the repaired-pair count.
Missing timestamps are ordering boundaries; non-adjacent or remaining disorder
still raises `NonMonotonicTimeError`. The default remains strict source order.

The adapter intentionally bypasses the backend's high-level postprocessing.
See [the decision record](../adr/0004-neware-strict-records.md).

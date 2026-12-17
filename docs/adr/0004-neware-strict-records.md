# 0004: Strict Neware records and recorded timestamps

Status: accepted; split-NDAX time superseded by
[0010](0010-neware-step-clock-time.md).

The audited NewareNDA 2026.6.11 high-level functions sort or deduplicate NDA
measurements and interpolate split NDAX timestamps. These operations conflict
with the canonical ingestion contract. Use isolated low-level decoders for
full records and structural block decoding for split records; pin the backend
until newer versions pass the adapter regressions.

Use recorded timestamps rather than resetting step clocks. For split layouts,
reproduce NewareNDA's timestamp-only reconstruction from recorded `dt`: forward
fill the increment between checkpoints and restore each exact checkpoint value.
Report every reconstructed timestamp. Preserve duplicate finite times and reject
conflicting timestamp/dt checkpoints or unknown framing rather than selecting or
dropping them. Trailing all-zero split primary slots beyond the final nonzero slot
and checkpoint are reserved padding; interior zero slots remain measurements.
Unknown layouts fail explicitly.

This reduces automatic compatibility with some files accepted by the backend,
but keeps scientific transformations reviewable. Additional layouts require
documented framing and regression fixtures before acceptance.

An explicit `reorder_time=True` exception may swap complete adjacent records
whose two finite recorded timestamps are inverted. It uses one-record lookahead,
never crosses a missing timestamp, preserves stable order otherwise, reports the
repair, and leaves all remaining disorder to the canonical monotonicity failure.
The strict behavior remains the default.

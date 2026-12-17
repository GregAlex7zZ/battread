# Changelog

## 0.1.3 (Unreleased)

- Take split-NDAX elapsed time from the instrument step clock, starting each
  step at the preceding measurement, so recording-computer clock adjustments no
  longer stop conversion; report clock differences with `ClockDiscrepancyWarning`.

## 0.1.2

- Reconstruct split-NDAX timestamps from recorded dt using the audited NewareNDA
  policy, retaining exact checkpoints and reporting affected measurements.
- Add opt-in, constant-memory repair for adjacent inverted NDA/NDAX timestamp
  pairs, preserving complete measurements and emitting `ReorderedTimeWarning`.
- Prefer Total Time over Time in all CSVs, with normalized labels and declared units.
- Explain the preference in inspect(); preserve explicit overrides and remaining ambiguities.

## 0.1.1

- Recognize Neware measurement CSV exports with missing or unnamed `Step Type`;
  select `Total Time`, retaining generic and duplicate-clock ambiguity checks.

## 0.1.0

- Canonical float64 pandas schema, conservative recognition, unit conversion,
  validation and ordered merge of standardized DataFrames.
- Generic CSV/TXT, canonical Parquet/CSV/TXT, Bio-Logic MPR/MPT and experimental
  Neware NDA/NDAX readers; Neware CSV uses recognized Total Time.
- Measured-current precedence and signed capacity reconstruction only with
  established semantics; missing rows are retained and backward time fails.
- Streaming conversion and atomic output with safe overwrite behavior.
- Scientific regressions, licensed fixtures, Python compatibility CI and
  strict typing, lint and documentation checks.
- Bounded MPR metadata/record reads instead of full-memory ingestion, retaining
  Galvani's optional schema definitions and the public scientific API.
- Metadata-only MPR inspection and deterministic iterator cleanup; container
  framing/counts are validated and source mutation is detected.
- Verified opaque MPR overlay for accessory energy, impedance and step-time
  fields (115, 116, 175, 176, 177, 182) and four-byte padding field 215, using
  yadg's explicit layout; other unknown fields remain explicit failures.
- Layout/corruption/equivalence regressions and synthetic memory evidence.
- Simplified public documentation and an output-free introductory notebook
  with synthetic examples, large-file guidance and explicit column selection.

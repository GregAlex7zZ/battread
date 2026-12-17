# SPDX-FileCopyrightText: 2026 Alessandro Gregucci (battread contributions)
# SPDX-License-Identifier: GPL-3.0-or-later

"""Warning categories for recoverable data-quality conditions."""

from collections.abc import Mapping
from types import MappingProxyType


class DataStandardizationWarning(UserWarning):
    """Base class for all battread warnings."""


class MissingValueWarning(DataStandardizationWarning):
    """Report retained missing values in canonical columns."""

    affected_counts: Mapping[str, int]

    def __init__(self, affected_counts: Mapping[str, int]) -> None:
        """Copy per-column missing-row counts into an immutable warning payload.

        Use warnings.warn(MissingValueWarning(counts)) to expose both readable
        text and affected_counts. A caller's later mapping edits cannot change
        the warning; chunk counts can be summed across a streamed source.
        """
        counts = {column: int(count) for column, count in affected_counts.items()}
        self.affected_counts = MappingProxyType(counts)
        details = "\n".join(
            f"{column}: {count} {'row' if count == 1 else 'rows'}"
            for column, count in counts.items()
        )
        super().__init__(f"Standardized dataset contains missing values:\n{details}")


class PartialRecoveryWarning(DataStandardizationWarning):
    """Report a recoverable source irregularity."""


class MalformedValueWarning(PartialRecoveryWarning):
    """Report nonempty numeric cells retained as missing values."""

    affected_counts: Mapping[str, int]

    def __init__(self, affected_counts: Mapping[str, int]) -> None:
        """Record nonempty cells that failed numeric parsing without discarding rows.

        Copy the supplied per-column counts and format an actionable message.
        The malformed-value warning complements canonical missing-value reporting:
        its counts describe parsing failures rather than all missing source cells.
        """
        counts = {column: int(count) for column, count in affected_counts.items()}
        self.affected_counts = MappingProxyType(counts)
        details = ", ".join(f"{column}: {count}" for column, count in counts.items())
        super().__init__(f"Malformed numeric cells were retained as NaN ({details}).")


class ReorderedTimeWarning(PartialRecoveryWarning):
    """Report adjacent timestamped records reordered during Neware ingestion."""

    affected_count: int

    def __init__(self, affected_count: int) -> None:
        """Record the number of adjacent inverted pairs repaired explicitly."""
        self.affected_count = int(affected_count)
        noun = "pair" if self.affected_count == 1 else "pairs"
        super().__init__(
            f"Reordered {self.affected_count} adjacent Neware timestamp {noun}."
        )


class InterpolatedTimeWarning(PartialRecoveryWarning):
    """Report split-NDAX timestamps reconstructed from recorded dt values."""

    affected_count: int

    def __init__(self, affected_count: int) -> None:
        """Record how many measurement timestamps were reconstructed."""
        self.affected_count = int(affected_count)
        noun = "timestamp" if self.affected_count == 1 else "timestamps"
        super().__init__(
            f"Reconstructed {self.affected_count} split-NDAX {noun} from recorded dt."
        )


class ClockDiscrepancyWarning(PartialRecoveryWarning):
    """Report split-NDAX points where the computer clock disagreed with the cycler.

    Elapsed time follows the instrument's step clock. A recording-computer clock
    adjustment, or an unrecorded pause, appears as such a discrepancy.
    """

    affected_count: int
    largest_s: float

    def __init__(self, affected_count: int, largest_s: float) -> None:
        """Record how many checkpoint intervals disagreed and the largest offset."""
        self.affected_count = int(affected_count)
        self.largest_s = float(largest_s)
        noun = "interval" if self.affected_count == 1 else "intervals"
        super().__init__(
            "Recording-computer clock differed from the Neware step clock in "
            f"{self.affected_count} checkpoint {noun} "
            f"(largest {self.largest_s:+.3f} s); elapsed time follows the step clock."
        )

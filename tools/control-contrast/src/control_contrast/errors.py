"""Every reason this package refuses to give an answer.

All of them derive from :class:`ControlContrastError`. The message says what is
missing or wrong; ``error.fix`` says what would put it right.
"""


class ControlContrastError(Exception):
    """Base class: the analysis was refused, or an input was not usable."""

    fix = "Correct the request; docs/API.md lists what each command and function accepts."

    def __init__(self, message: str, fix: str = ""):
        super().__init__(message)
        if fix:
            self.fix = fix


class MissingControlError(ControlContrastError):
    """A leg-versus-abdomen difference was asked for with no control arm to set beside it."""

    fix = "Name a control dataset as the second argument. `control-contrast list` shows which have control women."


class UnusableDatasetError(ControlContrastError):
    """The dataset is registered with the reason it cannot answer the depot question."""

    fix = "Use another dataset."


class TooFewPairsError(ControlContrastError):
    """An arm has too few women with both depots sampled."""

    fix = "Use a dataset with more women sampled at both sites. Samples from different women cannot be paired."


class DepotLabelError(ControlContrastError):
    """Positional genes contradict the leg and abdomen labels."""

    fix = "Check the depot column of the sample sheet against the source, then ask the authors where the samples were taken."


class DatasetError(ControlContrastError):
    """A dataset description, sample sheet or count matrix is inconsistent."""

    fix = "Correct the file named above. docs/ADDING-A-DATASET.md explains every field."


class ChecksumError(ControlContrastError):
    """A downloaded file is not the file the published results were computed from."""

    fix = ("Delete the file and run again. If it still differs, the archive has changed it, and results from the new "
           "file are not the published ones.")

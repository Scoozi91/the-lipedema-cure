"""Leg-versus-abdomen differences in lipedema, never without the control number beside them.

    >>> import control_contrast as cc
    >>> result = cc.run("PRJNA940039")          # lipedema and control women, same study
    >>> print(result.gene("CYP19A1"))           # both numbers, and the difference between them
    >>> cc.run("GSE274137")                     # no control women: MissingControlError
    >>> cc.run("GSE274137", control="GSE306796")

See README.md for what the results can and cannot support.
"""
from .checks import STATES, Check
from .contrast import ANSWERS, GATES, VERDICTS, DepotContrast, GeneResult, Settings, run
from .datasets import Cohort, Dataset, available, describe, load
from .errors import (
                     ChecksumError,
                     ControlContrastError,
                     DatasetError,
                     DepotLabelError,
                     MissingControlError,
                     TooFewPairsError,
                     UnusableDatasetError,
)

__version__ = "1.0.0"
__all__ = ["run", "DepotContrast", "GeneResult", "Settings", "VERDICTS", "GATES", "ANSWERS", "Check", "STATES",
           "available", "describe", "load", "Dataset", "Cohort",
           "ControlContrastError", "MissingControlError", "UnusableDatasetError", "TooFewPairsError",
           "DepotLabelError", "DatasetError", "ChecksumError"]

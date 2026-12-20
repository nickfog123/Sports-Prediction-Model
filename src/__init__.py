"""
nba-live-prob: real-time NBA player performance forecasting.

The package is organized as a one-directional pipeline::

    ingestion -> processing -> database -> features -> models
              -> simulation -> evaluation / analytics -> dashboard

Data collection (``ingestion``, ``processing``, ``database``) never imports
from prediction code (``features``, ``models``, ``simulation``). Subpackages
are deliberately not imported here, so ``import src`` stays cheap and has no
side effects: no network requests, no database files, no directory creation.
"""

__version__ = "0.1.0"

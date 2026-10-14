import os
import sys

_PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if _PROJECT_ROOT not in sys.path:
    sys.path.insert(0, _PROJECT_ROOT)

from backend.fusion.fusion import calculate_correlation_score, process_alert

__all__ = ["calculate_correlation_score", "process_alert"]

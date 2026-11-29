"""coachkit: the deterministic core scripts of the Coach.

Rule of the house: nothing in this package calls a model, except `grade.py`, which calls the
grader model only and never the tutor's. The schedule, the axis scores and the speech metrics
are computed here, never by the agent.
"""

__version__ = "0.8.0"

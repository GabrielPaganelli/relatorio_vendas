from __future__ import annotations
from dataclasses import dataclass

import numpy as np
from .SalesSheet import AnalyzedMonth

@dataclass
class Metrics:
    overall_average: float # every day of the month, including days that have not yet passed
    elapsed_average: float # average of the days that have already passed in the month
    non_zero_average: float # average of the days that have already passed in the month, excluding days with zero sales
    projected_total: float # projected total sales for the month, based on the elapsed average
    daily_goal: float # daily goal for the month, based on the overall goal and the total number of days in the month
    total_sold: float # total sales for the month, based on the elapsed average and the number of days that have already passed in the month

    @classmethod
    def compute(cls, goal, values: list[float], month = AnalyzedMonth) -> Metrics:
        non_zero_values = [v for v in values if v > 0]
        elapsed_average = float(np.mean(values[:month.elapsed_days]))

        return cls(
            overall_average = float(np.mean(values)),
            elapsed_average = elapsed_average,
            non_zero_average = float(np.mean(non_zero_values)) if non_zero_values else 0.0,
            projected_total = elapsed_average * month.total_days,
            daily_goal = goal / month.total_days,
            total_sold = float(np.sum(values))
        )
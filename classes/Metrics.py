from __future__ import annotations
from dataclasses import dataclass

import numpy as np
from .SalesSheet import AnalyzedMonth

@dataclass
class Metrics:
    overall_average: float # every day of the month, including days that have not yet passed
    elapsed_days_average: float # average of the days that have already passed in the month
    projected_total: float # projected total sales for the month, based on the elapsed average
    daily_goal: float # daily goal for the month, based on the overall goal and the total number of days in the month
    total_sold: float # total sales for the month, based on the elapsed average and the number of days that have already passed in the month
    needed_per_day: float # average sales needed per day for the remaining days of the month to reach the overall goal
    
    @classmethod
    def compute(cls, goal, values: list[float], month = AnalyzedMonth) -> Metrics:
        elapsed_days_average = float(np.mean(values[:month.elapsed_days]))
        total_sold = float(np.sum(values))
        remaning_days = month.total_days - month.elapsed_days
        needed_per_day = (max(goal - total_sold, 0) / remaning_days) if remaning_days else 0.0

        return cls(
            overall_average = float(np.mean(values)),
            elapsed_days_average = elapsed_days_average,
            projected_total = elapsed_days_average * month.total_days,
            needed_per_day = needed_per_day,
            daily_goal = goal / month.total_days,
            total_sold = total_sold
        )
from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np

from .Config import Config
from .Metrics import Metrics
from .SalesSheet import AnalyzedMonth
from .constants import BAR_COLOR, BAR_EDGER_COLOR, LABELS

class SalesChart:
    def __init__(
            self,
            config: Config,
            month: AnalyzedMonth,
            values: list[float],
            metrics: Metrics
    ):
        self.config = config
        self.month = month
        self.values = list(values)
        self.metrics = metrics
        self.days = np.arange(1, month.total_days + 1)
        self.ceiling = max(max(values), metrics.daily_goal, 500) * 1.15

    def _draw_bars(self, ax) -> None:
        bars = ax.bar(
            self.days,
            self.values,
            color= BAR_COLOR,
            edgecolor= BAR_EDGER_COLOR,
            label = LABELS['daily_sales'],
            zorder = 2
        )

    def draw(self):
        fig, ax = plt.subplots(figsize=(16,8), constrained_layout=True)
        self._draw_bars(ax)
        return fig
from __future__ import annotations

import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, MultipleLocator
import numpy as np

from .Config import Config
from .Metrics import Metrics
from .SalesSheet import AnalyzedMonth
from .constants import BAR_COLOR, BAR_EDGER_COLOR, LABELS, WEEK_COLORS, AVERAGE_LINES, MONTHS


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
        self.ceiling = max(values) + 500

    def _draw_bars(self, ax) -> None:
        bars = ax.bar(
            self.days,
            self.values,
            color=BAR_COLOR,
            edgecolor=BAR_EDGER_COLOR,
            label=LABELS['daily_sales'],
            zorder=2
        )

        ax.bar_label(bars, padding=2, fontsize=10, rotation=90, zorder=3)

    def draw(self):
        fig, ax = plt.subplots(figsize=(16, 8), constrained_layout=True)

        references_lines = [
            (self.metrics.daily_goal, AVERAGE_LINES['daily_goal']
             ['color'], f"Média Para Meta: {self.metrics.daily_goal:.0f}"),
            (self.metrics.elapsed_days_average, AVERAGE_LINES['elapsed_days_average']
             ['color'], f"Média dos dias passados: {self.metrics.elapsed_days_average:.0f}"),
        ]

        for value, color, label in references_lines:
            ax.axhline(value, color=color, linestyle='--',
                       label=label, linewidth=2, zorder=2)

        ax.text(
            0.99,
            0.96,
            f"Estimativa Agregado Final: R$ {self.metrics.projected_total:,.0f}",
            transform=ax.transAxes,
            ha='right',
            va='top',
            fontsize=9,
            fontweight='bold',
            color='blue',
            bbox=dict(
                boxstyle='round,pad=0.4',
                facecolor='lightyellow',
                edgecolor='blue',
                alpha=0.8,
            ),
        )
        ax.text(
            0.01,
            0.96,
            f"Total vendido: R$ {self.metrics.total_sold:,.0f}",
            transform=ax.transAxes,
            ha='left',
            va='top',
            fontsize=9,
            fontweight='bold',
            color='blue',
            bbox=dict(
                boxstyle='round,pad=0.4',
                facecolor='lightyellow',
                edgecolor='blue',
                alpha=0.8,
            ),
        )

        for week in range(5):
            initial = week * 7 + 0.5
            end = min(initial + 7, self.month.total_days + 0.5)
            if initial > self.month.total_days:
                break

            colors = WEEK_COLORS[week % len(WEEK_COLORS)]
            ax.axvspan(initial, end, facecolor=colors, alpha=0.3, zorder=0)

            centro = (initial + end) / 2
            ax.text(
                centro,
                self.ceiling * 0.99,
                f'Sem {week + 1}',
                ha='center',
                va='top',
                fontsize=7,
                color='gray',
                fontstyle='italic',
            )

        ax.set_xlim(0.4, self.month.total_days + 0.5)
        ax.set_xticks(self.days)
        ax.set_ylim(0, self.ceiling)
        ax.set_title(
            f"Vendas de {MONTHS[self.month.month]}/{self.month.year} — {self.config.estabilishment} "
            f"— Meta ({self.config.goal:,.0f})",
        )
        ax.set_xlabel(LABELS['x_axis'])
        ax.set_ylabel(LABELS['daily_sales'])

        ax2 = ax.twinx()

        n = min(self.month.elapsed_days, len(self.values), len(self.days))
        elapsed_days = self.days[:n]
        accumulated_total = np.cumsum(self.values[:n])

        if n:
            ax2.fill_between(
                elapsed_days,
                accumulated_total,
                color='seagreen',
                alpha=0.15,
            )
            ax2.plot(
                elapsed_days,
                accumulated_total,
                color='seagreen',
                linewidth=2.5,
                marker='o',
                markersize=3,
                label=f'Total vendido: R$ {accumulated_total[-1]:,.0f}',
            )
            ax2.plot(
                [elapsed_days[-1], self.month.total_days],
                [accumulated_total[-1], self.metrics.projected_total],
                color='blue',
                linestyle='--',
                linewidth=1.5,
                alpha=0.6,
                label=f"Projeção: R$ {self.metrics.projected_total:,.0f}",
            )

        ax2.plot(
            self.days,
            self.days * self.metrics.daily_goal,
            color='purple',
            linestyle=':',
            linewidth=1.8,
            alpha=0.7,
            label='Ritmo ideal da meta',
        )

        ax2.axhline(self.config.goal, color='purple', linewidth=1, alpha=0.4)
        ax2.text(
            0.5,
            self.config.goal,
            f'Meta R$ {self.config.goal:,.0f}',
            color='purple',
            va='bottom',
            fontsize=8,
            alpha=0.7,
        )

        current_total = accumulated_total[-1] if n else 0
        teto_ax2 = max(self.config.goal, self.metrics.projected_total, current_total) * 1.1
        ax2.set_ylim(0, teto_ax2)
        ax2.yaxis.set_major_locator(MultipleLocator(5000))  # Grade de 5k em 5k
        ax2.set_ylabel('Acumulado (R$)', color='seagreen')
        ax2.tick_params(axis='y', colors='seagreen')
        ax2.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f'{v/1000:.0f}k'))

        ax2.grid(
            axis='y',
            which='major',
            linestyle='--',
            linewidth=0.7,
            color='seagreen',
            alpha=0.25,
            zorder=1,
        )

        ax.set_zorder(ax2.get_zorder() + 1)
        ax.patch.set_visible(False)

        h1, l1 = ax.get_legend_handles_labels()
        h2, l2 = ax2.get_legend_handles_labels()
        ax.legend(
            h1 + h2, l1 + l2, loc='upper left', bbox_to_anchor=(1.12, 1), borderaxespad=0
        )

        ax.tick_params(axis='x', rotation=45)
        self._draw_bars(ax)
        return fig

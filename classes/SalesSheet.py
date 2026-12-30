import calendar
import io
import urllib.parse
import urllib.request

from datetime import date

import logging

import pandas as pd

from .Config import Config

from dataclasses import dataclass

logger = logging.getLogger(__name__)

@dataclass(frozen=True)
class AnalyzedMonth:
    year: int
    month: int
    total_days: int
    elapsed_days: int

class SalesSheet:
    def __init__(self, config: Config):
        self.config = config

    def _download_tab(self, tab_name: str) -> pd.DataFrame:
        encoded_tab = urllib.parse.quote(tab_name)
        url = (f"https://docs.google.com/spreadsheets/d/{self.config.sheet_id}/gviz/tq?tqx=out:csv&sheet={encoded_tab}")
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=15) as response:
            csv_text = response.read().decode('utf-8')
        return pd.read_csv(io.StringIO(csv_text), header=None)

    @staticmethod
    def _parse_currency(raw):
        cleaned = (
            str(raw)
            .replace('R$', '')
            .replace('.', '')
            .replace(',', '.')
            .strip()
        )
        return float(cleaned)

    def get_analyzed_month(self, include_today: bool = True) -> AnalyzedMonth:
        df = self._download_tab('CONFIG')
        reference = pd.to_datetime(df.iat[0, 0])
        total_days = calendar.monthrange(reference.year, reference.month)[1]

        today = date.today()
        if (reference.year, reference.month) == (today.year, today.month):
            elapsed_days = today.day if include_today else today.day - 1
        else: elapsed_days = total_days

        return AnalyzedMonth(year=reference.year, month=reference.month, total_days=total_days, elapsed_days=elapsed_days)

    def fetch_daily_sales(self, total_days: int) -> list[float]:
        values: list[float] = []
        for day in range(1, total_days + 1):
            try:
                df = self._download_tab(f'{day:02d}')
                raw = df.iat[self.config.total_row, self.config.total_column]
                has_value = pd.notna(raw) and str(raw).strip() != ''
                values.append(self._parse_currency(raw) if has_value else 0.0)
            except Exception as error:
                logger.warning('Day %d: %s cold not be read', day, error)
                values.append(0.0)
        return values

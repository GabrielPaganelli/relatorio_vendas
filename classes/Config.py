from dataclasses import dataclass
import os
from dotenv import load_dotenv

@dataclass
class Config:
    sheet_id: str
    estabilishment: str
    goal: float
    total_row: int
    total_column: int

    @classmethod
    def from_env(cls):
        load_dotenv()

        return cls(
            sheet_id = os.getenv('SHEET_ID'),
            estabilishment = os.getenv('ESTABILISHMENT'),
            goal = float(os.getenv('GOAL')),
            total_row = int(os.getenv('TOTAL_ROW')),
            total_column = int(os.getenv('TOTAL_COLUMN'))
        )
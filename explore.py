''' DEVELOPMENT PLAYGROUND. RUN CELL BY CELL

NOT MEANT TO BE RUN WITH "python explore.py" BEACAUSE OF THE MAGIC COMMANDS
'''

#%% Auto-reload edited modules (no need to restart after edit a file)
%load_ext autoreload
%autoreload 2

#%% Imports
from pathlib import Path

import matplotlib.pyplot as plt

from classes.Config import Config
from classes.SalesSheet import SalesSheet
from classes.Metrics import Metrics
from classes.Chart import SalesChart

#%% Configuration
config = Config.from_env()
print(config)

#%% Month (fast: a single request
sheet = SalesSheet(config)
month = sheet.get_analyzed_month()
print(month)

#%% Daily Sales (slow: one request per day)
values = sheet.fetch_daily_sales(month.total_days)
print(len(values), values)

#%% Metrics
metrics = Metrics.compute(config.goal, values, month)
print(metrics)

#%% Chart
chart = SalesChart(config, month, values, metrics)
fig = chart.draw()
plt.show()

#%% Test
import urllib.request

url = f"https://docs.google.com/spreadsheets/d/{config.sheet_id}/gviz/tq?tqx=out:csv&sheet=CONFIG"
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
with urllib.request.urlopen(req, timeout=15) as response:
    print(response.status)
    print(response.read().decode('utf-8'))

# %%

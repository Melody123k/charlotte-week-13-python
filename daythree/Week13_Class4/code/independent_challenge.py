"""Practice C (25 min, independent).
No AI-generated answers, peer coding, or mentor code. Notes/docs allowed.
Complete save_daily_trend() ONLY; the supplied CLI helps test your function.
"""
from pathlib import Path
import argparse
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def save_daily_trend(df: pd.DataFrame, value_column: str, output_file: Path) -> Path:
    """Save one line chart showing DAILY SUM of value_column across all rows.

    Requirements:
    (1) Require nonempty df with columns 'date' and value_column; otherwise raise ValueError.
    (2) Parse dates and coerce numbers; reject invalid numeric values via ValueError.
    (3) Group by date, sum value_column, and sort dates ascending.
    (4) Draw a labelled time-series line plot with title and units in ylabel if known.
    (5) Create output parent directory, save PNG, close figure and return output_file.
    Do not mutate the caller's df. Do not use pre-written solutions.
    """
   
    if df.empty:
        raise ValueError("DataFrame is empty")

    required = {'date', value_column}
    missing = required - set(df.columns)

    if missing:
        raise ValueError(f"Missing columns: {sorted(missing)}")

    work = df.copy()

    work['date'] = pd.to_datetime(work['date'], errors='coerce')

    if work['date'].isna().any():
        raise ValueError("Invalid date values")

    work[value_column] = pd.to_numeric(
        work[value_column], errors='coerce'
    )

    if work[value_column].isna().any():
        raise ValueError("Invalid numeric values")

    daily = work.groupby('date')[value_column].sum().sort_index()

    fig, ax = plt.subplots()
    ax.plot(daily.index, daily.values, marker='o')

    ax.set_title(f'Daily {value_column} Trend')
    ax.set_xlabel('Date')

    if value_column == 'revenue_usd':
        ax.set_ylabel('Revenue (USD)')
    else:
        ax.set_ylabel(value_column.replace('_', ' ').title())

    fig.autofmt_xdate()

    output_file.parent.mkdir(parents=True, exist_ok=True)

    fig.savefig(output_file)
    plt.close(fig)

    return output_file


def main():
    p=argparse.ArgumentParser();p.add_argument('--input-dir',type=Path,required=True);p.add_argument('--output-dir',type=Path,required=True)
    a=p.parse_args(); files=sorted(a.input_dir.glob('*.csv'))
    if not files:raise FileNotFoundError('No CSV batches')
    df=pd.concat([pd.read_csv(p) for p in files],ignore_index=True)
    outfile=save_daily_trend(df,'revenue_usd',a.output_dir/'daily_revenue.png')
    print('Saved:',outfile)
if __name__=='__main__':main()

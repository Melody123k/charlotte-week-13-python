
"""Practice B (guided): operations CSV batches -> four-panel PNG/PDF.

Use Practice A as a model. Complete each TODO; instructor offers hints.
Do not make unsupported real-world NPT claims from these synthetic data.
"""

import argparse
from pathlib import Path

import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns


REQUIRED = {
    'date',
    'well_id',
    'pressure_psi',
    'oil_rate_bpd',
    'downtime_hours'
}


def load_operations(input_dir: Path) -> pd.DataFrame:
    paths = sorted(input_dir.glob('*.csv'))

    if not paths:
        raise FileNotFoundError('No input CSV batches found')

    df = pd.concat(
        [pd.read_csv(p) for p in paths],
        ignore_index=True
    )

    missing = REQUIRED - set(df.columns)

    if missing:
        raise ValueError(
            f'Missing required columns: {sorted(missing)}'
        )

    df['date'] = pd.to_datetime(
        df['date'],
        errors='raise'
    )

    for col in (
        'pressure_psi',
        'oil_rate_bpd',
        'downtime_hours'
    ):
        df[col] = pd.to_numeric(
            df[col],
            errors='raise'
        )

    df = df.sort_values(
        ['date', 'well_id']
    ).reset_index(drop=True)

    return df


def make_dashboard(df: pd.DataFrame, output_dir: Path):
    output_dir.mkdir(
        parents=True,
        exist_ok=True
    )

    fig, axes = plt.subplots(
        2, 2,
        figsize=(12, 8),
        layout='constrained'
    )

    # Oil production line chart
    sns.lineplot(
        data=df,
        x='date',
        y='oil_rate_bpd',
        hue='well_id',
        ax=axes[0, 0]
    )

    # Pressure line chart
    sns.lineplot(
        data=df,
        x='date',
        y='pressure_psi',
        hue='well_id',
        ax=axes[0, 1]
    )

    # Total downtime bar chart
    downtime = df.groupby(
        'well_id',
        as_index=False
    )['downtime_hours'].sum()

    sns.barplot(
        data=downtime,
        x='well_id',
        y='downtime_hours',
        ax=axes[1, 0]
    )

    # Correlation heatmap
    correlation = df[
        [
            'pressure_psi',
            'oil_rate_bpd',
            'downtime_hours'
        ]
    ].corr()

    sns.heatmap(
        correlation,
        annot=True,
        cmap='coolwarm',
        ax=axes[1, 1]
    )

    # Chart titles and labels
    axes[0, 0].set(
        title='Oil Production Over Time',
        xlabel='Date',
        ylabel='Oil Rate (barrels per day)'
    )

    axes[0, 1].set(
        title='Pressure Over Time',
        xlabel='Date',
        ylabel='Pressure (psi)'
    )

    axes[1, 0].set(
        title='Total Downtime by Well',
        xlabel='Well',
        ylabel='Downtime (hours)'
    )

    axes[1, 1].set_title(
        'Correlation Between Measurements'
    )

    fig.suptitle(
        'SYNTHETIC OPERATIONS DASHBOARD',
        fontsize=15,
        fontweight='bold'
    )

    # Save PNG and PDF
    fig.savefig(
        output_dir / 'operations_dashboard.png',
        dpi=180
    )

    fig.savefig(
        output_dir / 'operations_dashboard.pdf'
    )

    plt.close(fig)


def main():
    parser = argparse.ArgumentParser()

    parser.add_argument(
        '--input-dir',
        type=Path,
        required=True
    )

    parser.add_argument(
        '--output-dir',
        type=Path,
        required=True
    )

    args = parser.parse_args()

    df = load_operations(args.input_dir)

    make_dashboard(
        df,
        args.output_dir
    )

    print(f'Loaded {len(df)} operations records.')
    print('Dashboard saved successfully.')


if __name__ == '__main__':
    main()


"""Week 13 Class 5 independent assessment.

Sample:
python code/assessment_starter.py --input data/synthetic_well_daily.csv --output-dir outputs
"""

import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

REQUIRED = {
    "date",
    "well_id",
    "oil_rate_bpd",
    "pressure_psi",
    "downtime_hours"
}


def load_and_clean(input_file: Path) -> pd.DataFrame:
    """Return a clean, chronologically sorted DataFrame; preserve missing pressures."""

    # TODO 1: Read CSV and handle missing file
    if not input_file.exists():
        raise FileNotFoundError(f"Input file not found: {input_file}")

    df = pd.read_csv(input_file)

    # TODO 2: Check required columns
    missing = REQUIRED - set(df.columns)

    if missing:
        raise ValueError(
            f"Missing required columns: {sorted(missing)}"
        )

    # TODO 3: Convert date to datetime and reject invalid dates
    df["date"] = pd.to_datetime(
        df["date"],
        errors="coerce"
    )

    if df["date"].isna().any():
        raise ValueError("Invalid or missing dates found in dataset.")

    # TODO 4: Convert numeric measurement columns
    numeric_columns = [
        "oil_rate_bpd",
        "pressure_psi",
        "downtime_hours"
    ]

    for column in numeric_columns:
        df[column] = pd.to_numeric(
            df[column],
            errors="coerce"
        )

    # TODO 5: Handle missing pressure honestly
    # Missing pressure readings are preserved as NaN.
    # Invalid oil rates and downtime values are rejected.
    if df["oil_rate_bpd"].isna().any():
        raise ValueError("Missing or invalid oil rate values found.")

    if df["downtime_hours"].isna().any():
        raise ValueError("Missing or invalid downtime values found.")

    if (df["oil_rate_bpd"] < 0).any():
        raise ValueError("Oil rate cannot be negative.")

    if (df["downtime_hours"] < 0).any():
        raise ValueError("Downtime cannot be negative.")

    if (df["pressure_psi"].dropna() <= 0).any():
        raise ValueError("Pressure readings must be positive.")

    if df["well_id"].isna().any():
        raise ValueError("Missing well_id values found.")

    # TODO 6: Sort chronologically
    df = df.sort_values(
        by=["date", "well_id"]
    ).reset_index(drop=True)

    return df


def make_dashboard(
    df: pd.DataFrame,
    output_dir: Path
) -> tuple[Path, Path]:
    """Create and save a 2x2 chart to PNG and PDF; return both paths."""

    # TODO 7: Create output directory and 2x2 subplots
    output_dir.mkdir(
        parents=True,
        exist_ok=True
    )

    fig, axes = plt.subplots(
        2,
        2,
        figsize=(15, 10)
    )

    fig.suptitle(
    "SYNTHETIC TRAINING DATA — WELL OPERATIONS HEALTH DASHBOARD",
    fontsize=16,
    fontweight="bold"
)

    # TODO 8: Oil production trend by well
    sns.lineplot(
        data=df,
        x="date",
        y="oil_rate_bpd",
        hue="well_id",
        marker="o",
        ax=axes[0, 0]
    )

    axes[0, 0].set_title("Daily Oil Production Trend")
    axes[0, 0].set_xlabel("Date")
    axes[0, 0].set_ylabel("Oil Rate (barrels per day)")
    axes[0, 0].tick_params(axis="x", rotation=45)

    # TODO 9: Pressure trend by well on logarithmic y-axis
    sns.lineplot(
        data=df.dropna(subset=["pressure_psi"]),
        x="date",
        y="pressure_psi",
        hue="well_id",
        marker="o",
        ax=axes[0, 1]
    )

    axes[0, 1].set_yscale("log")
    axes[0, 1].set_title("Daily Pressure Trend (Log Scale)")
    axes[0, 1].set_xlabel("Date")
    axes[0, 1].set_ylabel("Pressure (psi)")
    axes[0, 1].tick_params(axis="x", rotation=45)

    # TODO 10: Downtime sum per well
    downtime = (
        df.groupby("well_id", as_index=False)["downtime_hours"]
        .sum()
    )

    sns.barplot(
        data=downtime,
        x="well_id",
        y="downtime_hours",
        hue="well_id",
        legend=False,
        ax=axes[1, 0]
    )

    axes[1, 0].set_title("Total Downtime by Well")
    axes[1, 0].set_xlabel("Well")
    axes[1, 0].set_ylabel("Total Downtime (hours)")

    # TODO 11: Numeric correlation heatmap
    correlation = df[
        [
            "oil_rate_bpd",
            "pressure_psi",
            "downtime_hours"
        ]
    ].corr()

    sns.heatmap(
        correlation,
        annot=True,
        cmap="coolwarm",
        fmt=".2f",
        vmin=-1,
        vmax=1,
        ax=axes[1, 1]
    )

    axes[1, 1].set_title("Operational Variables Correlation")

    # TODO 12: Improve layout and add date information
    fig.tight_layout(rect=[0, 0, 1, 0.95])

    # TODO 13: Save PNG and PDF and close figure
    png_path = output_dir / "well_health_dashboard.png"
    pdf_path = output_dir / "well_health_dashboard.pdf"

    fig.savefig(
        png_path,
        dpi=300,
        bbox_inches="tight"
    )

    fig.savefig(
        pdf_path,
        bbox_inches="tight"
    )

    plt.close(fig)

    return png_path, pdf_path


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Synthetic well operations dashboard"
    )

    parser.add_argument(
        "--input",
        type=Path,
        required=True
    )

    parser.add_argument(
        "--output-dir",
        type=Path,
        required=True
    )

    args = parser.parse_args()

    df = load_and_clean(args.input)

    files = make_dashboard(
        df,
        args.output_dir
    )

    print("Saved:", *files)


if __name__ == "__main__":
    main()

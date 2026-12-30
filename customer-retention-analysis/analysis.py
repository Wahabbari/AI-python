from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

DATA_PATH = Path("data/churn_data.csv")
OUTPUT_DIR = Path("outputs")
OUTPUT_DIR.mkdir(exist_ok=True)


def load_and_clean(path: Path) -> pd.DataFrame:
    df = pd.read_csv(path)
    df.columns = [c.strip().lower().replace(" ", "_") for c in df.columns]

    if "totalcharges" in df.columns:
        df["totalcharges"] = pd.to_numeric(df["totalcharges"], errors="coerce").fillna(0.0)

    if "churn" in df.columns:
        churn_series = df["churn"]
        if pd.api.types.is_string_dtype(churn_series) or churn_series.dtype == object:
            df["churn_flag"] = (
                churn_series.astype(str).str.strip().str.lower().map({"yes": 1, "no": 0})
            )
        else:
            df["churn_flag"] = churn_series.astype(int)

    bins = [-1, 6, 12, 24, 48, np.inf]
    labels = ["0-6m", "7-12m", "13-24m", "25-48m", "48m+"]
    df["tenure_group"] = pd.cut(df["tenure"], bins=bins, labels=labels)
    return df.drop_duplicates()


def summarize_retention(df: pd.DataFrame) -> None:
    print(f"Total customers: {len(df)}")
    print(f"Overall churn rate: {df['churn_flag'].mean() * 100:.2f}%")
    mrr_at_risk = df.loc[df["churn_flag"] == 1, "monthlycharges"].sum()
    print(f"Monthly revenue at risk (churned segment): ${mrr_at_risk:,.2f}")

    if "contract" in df.columns:
        by_contract = (
            df.groupby("contract", observed=False)
            .agg(
                customers=("churn_flag", "count"),
                churn_rate_pct=("churn_flag", lambda s: s.mean() * 100),
                lost_mrr=("monthlycharges", lambda s: s[df.loc[s.index, "churn_flag"] == 1].sum()),
            )
            .sort_values("churn_rate_pct", ascending=False)
        )
        print("\nChurn by contract:")
        print(by_contract.round(2))


def _style_axis(ax: plt.Axes) -> None:
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#cbd5e1")
    ax.spines["bottom"].set_color("#cbd5e1")
    ax.tick_params(colors="#475569", labelsize=10)
    ax.yaxis.grid(True, linestyle="--", alpha=0.5, color="#cbd5e1")
    ax.set_axisbelow(True)


def plot_charts(df: pd.DataFrame) -> None:
    plt.rcParams["font.sans-serif"] = "DejaVu Sans"

    # Chart 1: Churn Rate by Contract
    if "contract" in df.columns:
        rates = (df.groupby("contract")["churn_flag"].mean() * 100).sort_values(ascending=False)
        fig, ax = plt.subplots(figsize=(6.8, 4.4), facecolor="white")
        colors = ["#ef4444" if v > 30 else "#3b82f6" for v in rates.values]
        bars = ax.bar(rates.index, rates.values, color=colors, width=0.52, edgecolor="none")

        ax.set_title("Churn Rate by Contract Type", fontsize=13, fontweight="bold", color="#0f172a", pad=14)
        ax.set_ylabel("Churn Rate (%)", fontsize=10.5, color="#334155")
        ax.set_ylim(0, max(rates.max() * 1.25, 15))
        _style_axis(ax)

        for bar, val in zip(bars, rates.values):
            ax.text(
                bar.get_x() + bar.get_width() / 2,
                val + 1.8,
                f"{val:.1f}%",
                ha="center",
                va="bottom",
                fontsize=10,
                fontweight="bold",
                color="#1e293b",
            )

        plt.tight_layout()
        plt.savefig(OUTPUT_DIR / "churn_by_contract.png", dpi=160)
        plt.close()

    # Chart 2: Monthly Charges Comparison
    fig, ax = plt.subplots(figsize=(6.8, 4.4), facecolor="white")
    retained = df.loc[df["churn_flag"] == 0, "monthlycharges"].dropna()
    churned = df.loc[df["churn_flag"] == 1, "monthlycharges"].dropna()

    box = ax.boxplot(
        [retained, churned],
        tick_labels=["Retained", "Churned"],
        widths=0.4,
        patch_artist=True,
        medianprops={"color": "#0f172a", "linewidth": 2},
        boxprops={"linewidth": 1.2, "edgecolor": "#475569"},
        whiskerprops={"color": "#475569"},
        capprops={"color": "#475569"},
    )
    for patch, color in zip(box["boxes"], ["#dbeafe", "#fee2e2"]):
        patch.set_facecolor(color)

    ax.set_title("Monthly Charges: Retained vs. Churned", fontsize=13, fontweight="bold", color="#0f172a", pad=14)
    ax.set_ylabel("Monthly Charges ($)", fontsize=10.5, color="#334155")
    _style_axis(ax)

    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "tenure_vs_charges.png", dpi=160)
    plt.close()


if __name__ == "__main__":
    cleaned_df = load_and_clean(DATA_PATH)
    summarize_retention(cleaned_df)
    plot_charts(cleaned_df)
    print(f"\nSaved charts to {OUTPUT_DIR.resolve()}")
"""Benchmark : Or vs obligations vs actions (clôtures mensuelles, 5 ans)."""
import sys

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.ticker import LogLocator, NullFormatter, ScalarFormatter

TITLE = "Or vs obligations vs actions"
GROUPS = {'GLD': 'Or', 'TLT': 'Obligations', 'SPY': 'Actions'}
PALETTE = ["#2563eb", "#16a34a", "#dc2626", "#9333ea"]
MARKET = "Marché"  # reference series, always grey
STYLES = ["-", "--", ":", "-."]


def metrics(prices: pd.DataFrame) -> pd.DataFrame:
    rets = prices.pct_change().dropna()
    years = len(rets) / 12
    total = prices.iloc[-1] / prices.iloc[0] - 1
    cagr = (1 + total) ** (1 / years) - 1
    vol = rets.std() * np.sqrt(12)
    drawdown = (prices / prices.cummax() - 1).min()
    return pd.DataFrame({
        "Groupe": pd.Series(GROUPS),
        "Perf. totale": total,
        "Perf. annualisée": cagr,
        "Volatilité ann.": vol,
        "Rendement/risque": cagr / vol,  # shortcut: no risk-free rate, use a real Sharpe if rates matter
        "Pire baisse": drawdown,
    }).loc[prices.columns]


def self_check():
    m = metrics(pd.DataFrame({"X": [100.0, 50.0, 100.0]}))
    assert abs(m.loc["X", "Perf. totale"]) < 1e-12
    assert abs(m.loc["X", "Pire baisse"] + 0.5) < 1e-12


def main():
    self_check()
    prices = pd.read_csv("data/prices_monthly.csv", index_col="date")[list(GROUPS)]
    shown = metrics(prices).sort_values("Perf. annualisée", ascending=False)
    for col in ["Perf. totale", "Perf. annualisée", "Pire baisse"]:
        shown[col] = shown[col].map(lambda x: f"{x:+.1%}")
    shown["Volatilité ann."] = shown["Volatilité ann."].map(lambda x: f"{x:.1%}")
    shown["Rendement/risque"] = shown["Rendement/risque"].map(lambda x: f"{x:.2f}")
    print(shown.to_markdown() if "--md" in sys.argv else shown.to_string())

    print("\nCorrélation des rendements mensuels :")
    print(prices.pct_change().dropna().corr().round(2).to_string())

    base100 = prices / prices.iloc[0] * 100
    colors = {g: PALETTE[i] for i, g in enumerate(g for g in dict.fromkeys(GROUPS.values()) if g != MARKET)}
    colors[MARKET] = "#6b7280"
    seen = {}
    fig, ax = plt.subplots(figsize=(10, 5.5))
    for t, g in GROUPS.items():
        style = STYLES[seen.setdefault(g, -1) + 1]
        seen[g] += 1
        ax.plot(base100.index, base100[t], style, color=colors[g], label=f"{t} ({g})")
    ax.set_yscale("log")
    ax.yaxis.set_major_locator(LogLocator(subs=(1, 1.5, 2, 3, 4, 5, 6, 8)))
    ax.yaxis.set_major_formatter(ScalarFormatter())
    ax.yaxis.set_minor_formatter(NullFormatter())
    ax.set_title(f"{TITLE} : 100 investis en déc. 2021 (échelle log)")
    ax.set_xticks(base100.index[::6])
    ax.tick_params(axis="x", rotation=45)
    ax.grid(alpha=0.3)
    ax.legend()
    fig.tight_layout()
    fig.savefig("chart.png", dpi=150)


if __name__ == "__main__":
    main()

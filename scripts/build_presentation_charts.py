"""Build classy presentation charts from verified MySQL results."""

from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import numpy as np

OUT = Path(__file__).resolve().parents[1] / "docs" / "images" / "presentation"
OUT.mkdir(parents=True, exist_ok=True)

IVORY = "#F6F1E8"
INK = "#1C2430"
NAVY = "#1E3354"
GOLD = "#B0894F"
SLATE = "#5C6773"
CREAM = "#EFE6D6"
WHITE = "#FFFcf7"

plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "axes.edgecolor": "#D9D0C1",
        "axes.labelcolor": INK,
        "xtick.color": SLATE,
        "ytick.color": SLATE,
        "text.color": INK,
        "figure.facecolor": IVORY,
        "axes.facecolor": IVORY,
        "savefig.facecolor": IVORY,
        "axes.titleweight": "medium",
    }
)


def _style_ax(ax, title):
    ax.set_title(title, loc="left", fontsize=16, color=INK, pad=14)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#D9D0C1")
    ax.spines["bottom"].set_color("#D9D0C1")
    ax.grid(axis="y", color="#E6DDD0", linewidth=0.8)
    ax.set_axisbelow(True)


def save(fig, name):
    path = OUT / name
    fig.tight_layout()
    fig.savefig(path, dpi=180, bbox_inches="tight", pad_inches=0.28)
    plt.close(fig)
    return path


def category_revenue():
    labels = ["Clothing", "Accessories", "Footwear", "Outerwear"]
    values = [104264, 74200, 36093, 18524]
    colors = [NAVY, "#2F4A73", GOLD, "#C9B48A"]
    fig, ax = plt.subplots(figsize=(10.2, 5.4))
    bars = ax.bar(labels, values, color=colors, width=0.62)
    _style_ax(ax, "Revenue by category")
    ax.set_ylabel("Revenue ($)")
    ax.set_ylim(0, 120000)
    for bar, value in zip(bars, values):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            value + 2200,
            f"${value:,.0f}",
            ha="center",
            va="bottom",
            fontsize=10,
            color=INK,
        )
    return save(fig, "category_revenue.png")


def gender_revenue():
    labels = ["Male", "Female"]
    values = [157890, 75191]
    fig, ax = plt.subplots(figsize=(8.4, 5.2))
    bars = ax.bar(labels, values, color=[NAVY, GOLD], width=0.52)
    _style_ax(ax, "Revenue by gender")
    ax.set_ylabel("Revenue ($)")
    ax.set_ylim(0, 185000)
    for bar, value, share in zip(bars, values, ["68%", "32%"]):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            value + 3500,
            f"${value:,.0f}  ·  {share}",
            ha="center",
            va="bottom",
            fontsize=11,
            color=INK,
        )
    return save(fig, "gender_revenue.png")


def age_revenue():
    labels = ["Young Adult", "Middle-Aged", "Adult", "Senior"]
    values = [62143, 59197, 55978, 55763]
    fig, ax = plt.subplots(figsize=(10.2, 5.2))
    y = np.arange(len(labels))
    ax.barh(y, values, color=[NAVY, "#2F4A73", GOLD, "#C9B48A"], height=0.58)
    ax.set_yticks(y, labels)
    ax.invert_yaxis()
    _style_ax(ax, "Revenue by age group")
    ax.set_xlabel("Revenue ($)")
    ax.set_xlim(0, 74000)
    ax.grid(axis="x", color="#E6DDD0", linewidth=0.8)
    ax.grid(axis="y", visible=False)
    for i, value in enumerate(values):
        ax.text(value + 800, i, f"${value:,.0f}", va="center", fontsize=10, color=INK)
    return save(fig, "age_revenue.png")


def subscription_donut():
    fig, ax = plt.subplots(figsize=(7.2, 5.4))
    sizes = [2847, 1053]
    colors = [NAVY, GOLD]
    wedges, _ = ax.pie(
        sizes,
        colors=colors,
        startangle=90,
        wedgeprops=dict(width=0.42, edgecolor=IVORY, linewidth=3),
    )
    ax.text(0, 0.08, "73%", ha="center", va="center", fontsize=28, color=INK)
    ax.text(0, -0.16, "not subscribed", ha="center", va="center", fontsize=11, color=SLATE)
    ax.legend(
        wedges,
        ["No  2,847  ·  73%", "Yes  1,053  ·  27%"],
        loc="lower center",
        bbox_to_anchor=(0.5, -0.08),
        ncol=2,
        frameon=False,
    )
    ax.set_title("Customers by subscription status", loc="left", fontsize=16, color=INK, pad=8)
    return save(fig, "subscription_donut.png")


def shipping_bars():
    labels = ["Express", "Standard"]
    values = [60.48, 58.46]
    fig, ax = plt.subplots(figsize=(8.2, 5.2))
    bars = ax.bar(labels, values, color=[NAVY, GOLD], width=0.48)
    _style_ax(ax, "Average purchase by shipping type")
    ax.set_ylabel("Average purchase ($)")
    ax.set_ylim(50, 66)
    for bar, value in zip(bars, values):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            value + 0.25,
            f"${value:.2f}",
            ha="center",
            va="bottom",
            fontsize=12,
            color=INK,
        )
    return save(fig, "shipping_average.png")


def segments():
    labels = ["New", "Returning", "Loyal"]
    values = [83, 701, 3116]
    fig, ax = plt.subplots(figsize=(8.8, 5.2))
    bars = ax.bar(labels, values, color=["#C9B48A", GOLD, NAVY], width=0.55)
    _style_ax(ax, "Customers by loyalty segment")
    ax.set_ylabel("Customers")
    ax.set_ylim(0, 3600)
    for bar, value in zip(bars, values):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            value + 70,
            f"{value:,}",
            ha="center",
            va="bottom",
            fontsize=11,
            color=INK,
        )
    return save(fig, "loyalty_segments.png")


def discount_rates():
    labels = ["Hat", "Sneakers", "Coat", "Sweater", "Pants"]
    values = [50.00, 49.66, 49.07, 48.17, 47.37]
    fig, ax = plt.subplots(figsize=(10.0, 5.2))
    y = np.arange(len(labels))
    ax.barh(y, values, color=[NAVY, "#2F4A73", "#3E5C86", GOLD, "#C9B48A"], height=0.58)
    ax.set_yticks(y, labels)
    ax.invert_yaxis()
    _style_ax(ax, "Highest product discount rates")
    ax.set_xlabel("Discount rate (%)")
    ax.set_xlim(0, 62)
    ax.grid(axis="x", color="#E6DDD0", linewidth=0.8)
    ax.grid(axis="y", visible=False)
    for i, value in enumerate(values):
        ax.text(value + 0.6, i, f"{value:.2f}%", va="center", fontsize=10, color=INK)
    return save(fig, "discount_rates.png")


def top_ratings():
    labels = ["Gloves", "Sandals", "Boots", "Hat", "Skirt"]
    values = [3.86, 3.84, 3.82, 3.80, 3.78]
    fig, ax = plt.subplots(figsize=(10.0, 5.2))
    y = np.arange(len(labels))
    ax.barh(y, values, color=[NAVY, "#2F4A73", "#3E5C86", GOLD, "#C9B48A"], height=0.58)
    ax.set_yticks(y, labels)
    ax.invert_yaxis()
    _style_ax(ax, "Top products by average review rating")
    ax.set_xlabel("Average rating")
    ax.set_xlim(0, 5.0)
    ax.grid(axis="x", color="#E6DDD0", linewidth=0.8)
    ax.grid(axis="y", visible=False)
    for i, value in enumerate(values):
        ax.text(value + 0.008, i, f"{value:.2f}", va="center", fontsize=10, color=INK)
    return save(fig, "top_ratings.png")


def kpi_strip():
    fig, ax = plt.subplots(figsize=(12.4, 2.8))
    ax.set_xlim(0, 12.4)
    ax.set_ylim(0, 2.8)
    ax.axis("off")
    cards = [
        (0.2, "3,900", "Purchases"),
        (3.25, "$233,081", "Revenue"),
        (6.3, "$59.76", "Avg purchase"),
        (9.35, "3.75", "Avg rating"),
    ]
    for x, value, label in cards:
        box = FancyBboxPatch(
            (x, 0.28),
            2.75,
            2.2,
            boxstyle="round,pad=0.04,rounding_size=0.12",
            facecolor=WHITE,
            edgecolor="#E2D8C8",
            linewidth=1.2,
        )
        ax.add_patch(box)
        ax.text(x + 1.37, 1.48, value, ha="center", va="center", fontsize=22, color=NAVY)
        ax.text(x + 1.37, 0.78, label, ha="center", va="center", fontsize=11, color=SLATE)
    return save(fig, "kpi_strip.png")


if __name__ == "__main__":
    paths = [
        category_revenue(),
        gender_revenue(),
        age_revenue(),
        subscription_donut(),
        shipping_bars(),
        segments(),
        discount_rates(),
        top_ratings(),
        kpi_strip(),
    ]
    for path in paths:
        print(path)

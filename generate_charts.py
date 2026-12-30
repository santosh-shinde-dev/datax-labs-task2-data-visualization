"""
DataX Labs Internship - Task 2: Data Visualization and Storytelling
Dataset : Sample - Superstore.csv (Kaggle, windows-1252 encoding)
Author  : Santosh Bhagwan Shinde
"""

from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
from matplotlib.patches import Patch
from matplotlib.lines import Line2D

NAVY      = "#1B365D"
TEAL      = "#2A9D8F"
RED       = "#C0392B"
SLATE     = "#64748B"
DARK_TEXT = "#0F172A"
MUTED     = "#94A3B8"
GRID      = "#E2E8F0"
BG_SOFT   = "#F8FAFC"
AMBER     = "#B45309"

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Lato", "DejaVu Sans", "Liberation Sans"],
    "text.parse_math": False,          # Prevent $...$ from triggering LaTeX math mode!
    "axes.edgecolor": GRID,
    "axes.linewidth": 0.8,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "xtick.color": SLATE,
    "ytick.color": DARK_TEXT,
    "figure.facecolor": "white",
    "axes.facecolor": "white",
})

data_path = Path("dataset") / "Sample - Superstore.csv"
if not data_path.exists():
    data_path = Path("Sample - Superstore.csv")

df = pd.read_csv(data_path, encoding="windows-1252")
df["Product Name"] = df["Product Name"].astype(str).str.replace("\xa0", " ", regex=False).str.strip()
df["Order Date"] = pd.to_datetime(df["Order Date"], format="%m/%d/%Y")
df["Ship Date"] = pd.to_datetime(df["Ship Date"], format="%m/%d/%Y")
df["Year"] = df["Order Date"].dt.year
df["Month"] = df["Order Date"].dt.month
total_sales = df["Sales"].sum()

chart_dir = Path("_charts_tmp")
chart_dir.mkdir(exist_ok=True)

# --- Chart 1: Annual Sales & Profit Trajectory (2014-2017) ---
yr = df.groupby("Year").agg(Sales=("Sales", "sum"), Profit=("Profit", "sum"))
yr["Margin"] = yr["Profit"] / yr["Sales"] * 100
years = yr.index.astype(str).tolist()
x = np.arange(len(years))
w = 0.36

fig, ax1 = plt.subplots(figsize=(6.8, 3.25), dpi=260)
bars_s = ax1.bar(x - w/2, yr["Sales"]/1000, width=w, color=NAVY, label="Sales ($K)", zorder=3)
bars_p = ax1.bar(x + w/2, yr["Profit"]/1000, width=w, color=TEAL, label="Profit ($K)", zorder=3)

ax1.set_ylim(0, 1180)
ax1.set_xticks(x)
ax1.set_xticklabels(years, fontsize=10, fontweight="bold", color=DARK_TEXT)
ax1.set_yticks([0, 200, 400, 600, 800])
ax1.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f"${int(v)}K"))
ax1.tick_params(axis="y", labelsize=8.3, colors=SLATE)
ax1.yaxis.grid(True, color=GRID, linestyle="-", linewidth=0.7, zorder=0)
ax1.spines["left"].set_visible(False)

for b in bars_s:
    h = b.get_height()
    ax1.text(b.get_x() + b.get_width()/2, h + 18, f"${h:.0f}K",
             ha="center", va="bottom", fontsize=8.1, fontweight="bold", color=NAVY)
for b in bars_p:
    h = b.get_height()
    ax1.text(b.get_x() + b.get_width()/2, h + 18, f"${h:.1f}K",
             ha="center", va="bottom", fontsize=7.8, fontweight="bold", color=TEAL)

# Margin line placed cleanly ABOVE all bars in its own upper band
ax2 = ax1.twinx()
ax2.plot(x, yr["Margin"], color=AMBER, marker="o", linewidth=2.0, markersize=5.5, label="Profit Margin (%)", zorder=4)
ax2.set_ylim(-24, 16.8)
ax2.spines["top"].set_visible(False)
ax2.spines["left"].set_visible(False)
ax2.spines["right"].set_visible(False)
ax2.set_yticks([])
for i, m in enumerate(yr["Margin"]):
    ax2.text(x[i], m + 1.0, f"{m:.1f}%", ha="center", va="bottom",
             fontsize=7.6, fontweight="bold", color=AMBER,
             bbox=dict(boxstyle="round,pad=0.2", facecolor="#FFFBEB", edgecolor="#FCD34D", lw=0.7))

# Clean annotation in left open space above 2015 bar
ax1.annotate("2015: Sales -2.8% YoY\nyet Profit +24.4% YoY",
             xy=(0.82, 565), xytext=(0.45, 765),
             ha="center", fontsize=6.7, color=DARK_TEXT,
             bbox=dict(boxstyle="round,pad=0.26", facecolor=BG_SOFT, edgecolor=GRID, lw=0.7),
             arrowprops=dict(arrowstyle="->", color=MUTED, lw=0.9))

handles1, labels1 = ax1.get_legend_handles_labels()
handles2, labels2 = ax2.get_legend_handles_labels()
ax1.legend(handles1 + handles2, labels1 + labels2, loc="upper left", frameon=False,
           fontsize=8, ncol=3, bbox_to_anchor=(-0.02, 1.12))

fig.subplots_adjust(left=0.09, right=0.98, top=0.86, bottom=0.11)
fig.savefig(chart_dir / "c1_yearly.png", dpi=260)
plt.close(fig)

# --- Chart 2: Monthly Seasonality (4 Years Combined) ---
mo = df.groupby("Month").agg(Sales=("Sales", "sum"), Profit=("Profit", "sum"))
month_labels = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
xm = np.arange(12)
colors_m = [NAVY if m in [9, 10, 11, 12] else "#94A3B8" for m in range(1, 13)]

fig, ax = plt.subplots(figsize=(5.15, 3.25), dpi=260)
ax.axvspan(8.52, 11.48, color="#EFF6FF", zorder=0)
ax.bar(xm, mo["Sales"]/1000, color=colors_m, width=0.68, zorder=3)
ax.plot(xm, mo["Profit"]/1000, color=TEAL, marker="o", linewidth=1.8, markersize=4.2, label="Profit ($K)", zorder=4)
ax.set_ylim(0, 505)
ax.set_yticks([0, 100, 200, 300, 400])
ax.set_xticks(xm)
ax.set_xticklabels(month_labels, fontsize=7.9, color=DARK_TEXT)
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f"${int(v)}K"))
ax.tick_params(axis="y", labelsize=8.1, colors=SLATE)
ax.yaxis.grid(True, color=GRID, linestyle="-", linewidth=0.7, zorder=1)
ax.spines["left"].set_visible(False)

ax.text(10, mo.loc[11, "Sales"]/1000 + 10, f"${mo.loc[11,'Sales']/1000:.0f}K\n(Peak)",
        ha="center", va="bottom", fontsize=6.7, fontweight="bold", color=NAVY)
ax.text(1, mo.loc[2, "Sales"]/1000 + 10, f"${mo.loc[2,'Sales']/1000:.0f}K",
        ha="center", va="bottom", fontsize=6.7, color=SLATE)
ax.text(11, mo.loc[12, "Sales"]/1000 + 10, f"${mo.loc[12,'Sales']/1000:.0f}K",
        ha="center", va="bottom", fontsize=6.6, fontweight="bold", color=NAVY)

ax.text(10.0, 468, "Q4 = 38.2% of Sales", ha="center", va="center", fontsize=7.1,
        fontweight="bold", color=NAVY,
        bbox=dict(boxstyle="round,pad=0.22", facecolor="white", edgecolor="#BFDBFE", lw=0.7))

legend_elems = [
    Patch(facecolor=NAVY, label="Sales: Sep–Dec Peak"),
    Patch(facecolor="#94A3B8", label="Sales: Jan–Aug"),
    Line2D([0], [0], color=TEAL, marker="o", lw=1.8, markersize=4, label="Profit ($K)")
]
ax.legend(handles=legend_elems, loc="upper left", frameon=False, fontsize=7.1,
          ncol=2, bbox_to_anchor=(-0.03, 1.15))

fig.subplots_adjust(left=0.12, right=0.98, top=0.84, bottom=0.11)
fig.savefig(chart_dir / "c2_monthly.png", dpi=260)
plt.close(fig)

# --- Chart 3: Profit by Sub-Category ---
sub = df.groupby(["Category", "Sub-Category"]).agg(
    Sales=("Sales", "sum"),
    Profit=("Profit", "sum"),
    Qty=("Quantity", "sum"),
    AvgDisc=("Discount", "mean")
).reset_index().sort_values("Profit", ascending=True)

fig, ax = plt.subplots(figsize=(6.45, 4.75), dpi=260)
bar_cols = [TEAL if p >= 0 else RED for p in sub["Profit"]]
y_pos = np.arange(len(sub))
hbars = ax.barh(y_pos, sub["Profit"]/1000, color=bar_cols, height=0.68, zorder=3)
ax.axvline(0, color=DARK_TEXT, linewidth=0.9, zorder=4)
ax.set_xlim(-29, 71)
ax.set_yticks(y_pos)
ax.set_yticklabels(sub["Sub-Category"], fontsize=8.5, fontweight="bold", color=DARK_TEXT)
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f"${int(v)}K"))
ax.tick_params(axis="x", labelsize=8.0, colors=SLATE)
ax.xaxis.grid(True, color=GRID, linestyle="-", linewidth=0.7, zorder=0)
ax.spines["left"].set_visible(False)

for bar, p in zip(hbars, sub["Profit"]):
    val = p / 1000
    if val >= 0:
        ax.text(val + 0.9, bar.get_y() + bar.get_height()/2,
                f"+${val:.1f}K", va="center", ha="left", fontsize=7.4, fontweight="bold", color=TEAL)
    else:
        ax.text(val - 0.9, bar.get_y() + bar.get_height()/2,
                f"-${abs(val):.1f}K", va="center", ha="right", fontsize=7.4, fontweight="bold", color=RED)

leg_p2 = [Patch(facecolor=TEAL, label="Profitable (14 sub-categories)"),
          Patch(facecolor=RED, label="Loss-Making (3 sub-categories)")]
ax.legend(handles=leg_p2, loc="lower right", frameon=True, facecolor="white",
          edgecolor=GRID, fontsize=7.5)

fig.subplots_adjust(left=0.20, right=0.97, top=0.96, bottom=0.09)
fig.savefig(chart_dir / "c3_subcat_profit.png", dpi=260)
plt.close(fig)

# --- Chart 4: Sales vs. Profit Scatter Plot ---
cat_colors = {"Technology": NAVY, "Office Supplies": TEAL, "Furniture": "#D97706"}
fig, ax = plt.subplots(figsize=(5.35, 3.08), dpi=260)
ax.axhline(0, color=RED, linestyle="--", linewidth=0.9, alpha=0.8, zorder=1)
ax.axhspan(-25, 0, color="#FEF2F2", alpha=0.65, zorder=0)

for cat_name, grp in sub.groupby("Category"):
    ax.scatter(grp["Sales"]/1000, grp["Profit"]/1000,
               s=np.clip(grp["Qty"]*0.075, 42, 410),
               color=cat_colors[cat_name], alpha=0.88,
               edgecolors="white", linewidth=0.9, label=cat_name, zorder=3)

label_offsets = {
    "Copiers":     (9,  2,   "left",   "Copiers\n(37.2% margin)"),
    "Phones":      (-2, -16, "center", "Phones"),
    "Accessories": (13, 3,   "left",   "Accessories"),
    "Paper":       (13, 4,   "left",   "Paper (43%)"),
    "Binders":     (0,  16,  "center", "Binders"),
    "Chairs":      (0,  -16, "center", "Chairs"),
    "Storage":     (12, -11, "left",   "Storage"),
    "Machines":    (10, 6,   "left",   "Machines\n(1.8% margin)"),
    "Tables":      (10, 0,   "left",   "Tables (-$17.7K)"),
    "Bookcases":   (8,  -9,  "left",   "Bookcases"),
    "Supplies":    (0,  -12, "center", "Supplies"),
}
for _, row in sub.iterrows():
    sc = row["Sub-Category"]
    if sc in label_offsets:
        dx, dy, ha, txt = label_offsets[sc]
        c_txt = RED if row["Profit"] < 0 else DARK_TEXT
        ax.annotate(txt,
                    xy=(row["Sales"]/1000, row["Profit"]/1000),
                    xytext=(dx, dy), textcoords="offset points",
                    fontsize=6.5, fontweight="bold" if sc in ["Copiers", "Tables", "Machines"] else "normal",
                    color=c_txt, ha=ha, va="center")

ax.set_xlim(-12, 372)
ax.set_ylim(-25, 68)
ax.set_xlabel("Total Sales ($K)", fontsize=8.1, fontweight="bold", color=SLATE)
ax.set_ylabel("Total Profit ($K)", fontsize=8.1, fontweight="bold", color=SLATE)
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f"${int(v)}K"))
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f"${int(v)}K"))
ax.tick_params(labelsize=7.7, colors=SLATE)
ax.grid(True, color=GRID, linestyle="-", linewidth=0.6, zorder=0)

lgnd = ax.legend(loc="upper left", frameon=True, facecolor="white", edgecolor=GRID, fontsize=7.2, markerscale=0.65)
for h in lgnd.legendHandles:
    h.set_sizes([48])

ax.text(362, -22.5, "Loss Zone (< $0)", ha="right", va="bottom", fontsize=6.4,
        color=RED, style="italic", fontweight="bold")

fig.subplots_adjust(left=0.13, right=0.97, top=0.95, bottom=0.16)
fig.savefig(chart_dir / "c4_scatter.png", dpi=260)
plt.close(fig)

# --- Chart 5: Profit by Exact Discount Level ---
disc_df = df.groupby("Discount").agg(
    Sales=("Sales", "sum"), Profit=("Profit", "sum"), Rows=("Row ID", "count")
).reset_index()
disc_labels = [f"{int(round(d*100))}%" for d in disc_df["Discount"]]
xd = np.arange(len(disc_df))
d_cols = [TEAL if p >= 0 else RED for p in disc_df["Profit"]]

fig, ax = plt.subplots(figsize=(6.0, 2.72), dpi=260)
dbars = ax.bar(xd, disc_df["Profit"]/1000, color=d_cols, width=0.66, zorder=3)
ax.axhline(0, color=DARK_TEXT, linewidth=0.9, zorder=4)
ax.axvline(3.5, color=RED, linestyle="--", linewidth=1.2, zorder=4)
ax.axvspan(3.5, len(disc_df)-0.4, color="#FEF2F2", alpha=0.6, zorder=0)

ax.set_ylim(-76, 382)
ax.set_xticks(xd)
ax.set_xticklabels(disc_labels, fontsize=7.6, fontweight="bold", color=DARK_TEXT)
ax.set_xlabel("Discount Rate Applied to Order Line", fontsize=7.9, fontweight="bold", color=SLATE)
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f"${int(v)}K"))
ax.tick_params(axis="y", labelsize=7.7, colors=SLATE)
ax.yaxis.grid(True, color=GRID, linestyle="-", linewidth=0.6, zorder=0)
ax.spines["left"].set_visible(False)

for i, (b, p) in enumerate(zip(dbars, disc_df["Profit"])):
    val = p / 1000
    if i in [0, 3, 6, 10, 11]:
        if val >= 0:
            ax.text(b.get_x() + b.get_width()/2, val + 9, f"+${val:.0f}K",
                    ha="center", va="bottom", fontsize=6.7, fontweight="bold", color=TEAL)
        else:
            ax.text(b.get_x() + b.get_width()/2, val - 9, f"-${abs(val):.0f}K",
                    ha="center", va="top", fontsize=6.7, fontweight="bold", color=RED)

ax.text(7.5, 298, "THE 20% PROFIT CLIFF\n1,348 of 1,393 lines (96.8%)\nat >20% discount lose money\nTotal: -$135.4K",
        ha="center", va="top", fontsize=7.1, fontweight="bold", color=RED,
        bbox=dict(boxstyle="round,pad=0.35", facecolor="white", edgecolor="#FCA5A5", lw=0.8))

fig.subplots_adjust(left=0.11, right=0.98, top=0.95, bottom=0.18)
fig.savefig(chart_dir / "c5_discount_cliff.png", dpi=260)
plt.close(fig)

# --- Chart 6: Top 6 vs Bottom 6 States by Profit ---
st = df.groupby("State").agg(Sales=("Sales", "sum"), Profit=("Profit", "sum"), AvgDisc=("Discount", "mean")).reset_index()
top6 = st.sort_values("Profit", ascending=False).head(6)
bot6 = st.sort_values("Profit", ascending=True).head(6)
combo = pd.concat([bot6, top6], ignore_index=True).sort_values("Profit", ascending=True)

fig, ax = plt.subplots(figsize=(6.0, 2.95), dpi=260)
scols = [TEAL if p >= 0 else RED for p in combo["Profit"]]
ys = np.arange(len(combo))
sbars = ax.barh(ys, combo["Profit"]/1000, color=scols, height=0.67, zorder=3)
ax.axvline(0, color=DARK_TEXT, linewidth=0.9, zorder=4)
ax.set_xlim(-58, 112)
ax.set_yticks(ys)
ax.set_yticklabels(combo["State"], fontsize=7.8, fontweight="bold", color=DARK_TEXT)
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f"${int(v)}K"))
ax.tick_params(axis="x", labelsize=7.5, colors=SLATE)
ax.xaxis.grid(True, color=GRID, linestyle="-", linewidth=0.6, zorder=0)
ax.spines["left"].set_visible(False)

for b, p, d in zip(sbars, combo["Profit"], combo["AvgDisc"]):
    val = p / 1000
    d_pct = d * 100
    if val >= 0:
        ax.text(val + 1.5, b.get_y() + b.get_height()/2,
                f"+${val:.1f}K (disc {d_pct:.0f}%)",
                va="center", ha="left", fontsize=6.4, fontweight="bold", color=TEAL)
    else:
        ax.text(val - 1.5, b.get_y() + b.get_height()/2,
                f"-${abs(val):.1f}K ({d_pct:.0f}%)",
                va="center", ha="right", fontsize=6.4, fontweight="bold", color=RED)

fig.subplots_adjust(left=0.22, right=0.98, top=0.96, bottom=0.12)
fig.savefig(chart_dir / "c6_states.png", dpi=260)
plt.close(fig)

# --- Chart 7: Regional Sales & Profit Comparison ---
reg = df.groupby("Region").agg(Sales=("Sales", "sum"), Profit=("Profit", "sum"), AvgDisc=("Discount", "mean"))
reg["Margin"] = reg["Profit"] / reg["Sales"] * 100
reg = reg.sort_values("Profit", ascending=False)
xr = np.arange(len(reg))
rw = 0.35

fig, ax = plt.subplots(figsize=(5.55, 1.85), dpi=260)
rb_s = ax.bar(xr - rw/2, reg["Sales"]/1000, width=rw, color=NAVY, label="Sales ($K)", zorder=3)
rb_p = ax.bar(xr + rw/2, reg["Profit"]/1000, width=rw, color=TEAL, label="Profit ($K)", zorder=3)
ax.set_ylim(0, 910)
ax.set_xticks(xr)
ax.set_xticklabels([f"{r}\n(avg disc {d*100:.0f}%)" for r, d in zip(reg.index, reg["AvgDisc"])],
                   fontsize=7.6, fontweight="bold", color=DARK_TEXT)
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f"${int(v)}K"))
ax.tick_params(axis="y", labelsize=7.2, colors=SLATE)
ax.yaxis.grid(True, color=GRID, linewidth=0.6, zorder=0)
ax.spines["left"].set_visible(False)

for b in rb_s:
    ax.text(b.get_x() + b.get_width()/2, b.get_height() + 18, f"${b.get_height():.0f}K",
            ha="center", va="bottom", fontsize=6.7, fontweight="bold", color=NAVY)
for b, m in zip(rb_p, reg["Margin"]):
    ax.text(b.get_x() + b.get_width()/2, b.get_height() + 18, f"${b.get_height():.0f}K\n({m:.1f}%)",
            ha="center", va="bottom", fontsize=6.2, fontweight="bold", color=TEAL)

ax.legend(loc="upper right", frameon=False, fontsize=7.0, ncol=2)
fig.subplots_adjust(left=0.10, right=0.98, top=0.90, bottom=0.25)
fig.savefig(chart_dir / "c7_region.png", dpi=260)
plt.close(fig)

# --- Chart 8: Segment Sales & Margin Snapshot ---
seg = df.groupby("Segment").agg(Sales=("Sales", "sum"), Profit=("Profit", "sum"))
seg["Margin"] = seg["Profit"] / seg["Sales"] * 100
seg["Share"] = seg["Sales"] / total_sales * 100
seg = seg.sort_values("Sales", ascending=True)

fig, ax = plt.subplots(figsize=(5.55, 1.55), dpi=260)
yseg = np.arange(len(seg))
ax.barh(yseg, seg["Sales"]/1000, height=0.58, color=[SLATE, TEAL, NAVY], zorder=3)
ax.set_xlim(0, 2060)
ax.set_xticks([0, 400, 800, 1200, 1600])
ax.set_yticks(yseg)
ax.set_yticklabels(seg.index, fontsize=8.0, fontweight="bold", color=DARK_TEXT)
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f"${int(v)}K"))
ax.tick_params(axis="x", labelsize=7.2, colors=SLATE)
ax.xaxis.grid(True, color=GRID, linewidth=0.6, zorder=0)
ax.spines["left"].set_visible(False)

for i, (s, p, m, sh) in enumerate(zip(seg["Sales"], seg["Profit"], seg["Margin"], seg["Share"])):
    ax.text(s/1000 + 25, i, f"${s/1000:,.0f}K ({sh:.1f}%)  |  Profit ${p/1000:,.1f}K ({m:.1f}%)",
            va="center", ha="left", fontsize=6.7, fontweight="bold", color=DARK_TEXT)

fig.subplots_adjust(left=0.19, right=0.98, top=0.94, bottom=0.21)
fig.savefig(chart_dir / "c8_segment.png", dpi=260)
plt.close(fig)

print("All 8 polished charts regenerated!")

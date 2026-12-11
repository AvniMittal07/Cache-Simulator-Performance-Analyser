
# visualizer.py — Visualization Module for Cache Simulator


import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
from matplotlib.colors import LinearSegmentedColormap
from utils import hit_ratio



bg_color   = "#1a1a2e"    
text_color = "#e0e0e0"    
grid_color = "#2e2e4e"    

ALGO_COLORS = {
    "FIFO": "#98FF98",   
    "LRU" : "#ffd166",  
    "LFU" : "#8ecae6",  
    "MRU" : "#ff6b9d", 
     "Direct" : "#965ae9",

}
PALETTE = list(ALGO_COLORS.values())



def apply_theme(ax):
    """Applies dark theme to any axes."""
    ax.set_facecolor(bg_color)
    ax.tick_params(colors=text_color, labelsize=10)
    ax.xaxis.label.set_color(text_color)
    ax.yaxis.label.set_color(text_color)
    ax.title.set_color(text_color)
    for spine in ax.spines.values():
        spine.set_edgecolor(grid_color)
    ax.grid(True, linestyle='--', linewidth=0.5, color=grid_color, alpha=0.7)


def make_figure(figsize=(9, 5)):
    fig, ax = plt.subplots(figsize=figsize, facecolor=bg_color)
    apply_theme(ax)
    return fig, ax

def build_dataframe(sizes, results_dict):
  
    # Builds a pandas DataFrame from simulation results.
    # results_dict: {"FIFO": [(hits,misses), ...], "LRU": [...], ...}
    
    rows = []
    for algo, results in results_dict.items():
        for i, (hits, misses) in enumerate(results):
            total = hits + misses
            ratio = hit_ratio(hits, total) * 100
            rows.append({
                "CacheSize" : sizes[i],
                "Algorithm" : algo,
                "Hits"      : hits,
                "Misses"    : misses,
                "HitRatio"  : ratio
            })
    return pd.DataFrame(rows)


def print_dataframe_summary(df):
    print("\n[PANDAS SUMMARY TABLE]")
    print(df.to_string(index=False))
    print("\n[GROUPED STATS — Mean Hit Ratio per Algorithm]")
    grouped = df.groupby("Algorithm")["HitRatio"].agg(["mean", "max", "min"]).round(2)
    print(grouped)


#  Line Chart — Hit Ratio vs Cache Size
def plot_hit_ratio(df, save_path=None):
    fig, ax = make_figure(figsize=(9, 5))
    markers = ['o', 's', '^', 'D','^']
    styles = {
        "FIFO": "--",  # Dashed line
        "LRU": "-",    # Solid line
        "LFU": "-.",   # Dash-dot
        "MRU": ":",    # Dotted
        "Direct": "."  # Solid
    }

    for i, algo in enumerate(df["Algorithm"].unique()):
        subset = df[df["Algorithm"] == algo]
        color  = ALGO_COLORS.get(algo, PALETTE[i % len(PALETTE)])
        ax.plot(
            subset["CacheSize"], subset["HitRatio"],
            marker=markers[i % len(markers)], label=algo,
            linestyle=styles.get(algo, "-"),
            color=color, linewidth=2.5, markersize=8,
            markerfacecolor=color, markeredgecolor=bg_color, markeredgewidth=1.5
        )

    ax.set_title("Cache Hit Ratio vs Cache Size", fontsize=14, fontweight='bold', color=text_color)
    ax.set_xlabel("Cache Size", color=text_color)
    ax.set_ylabel("Hit Ratio (%)", color=text_color)
    ax.set_xticks(df["CacheSize"].unique())
    ax.tick_params(colors=text_color)
    ax.legend(fontsize=10, facecolor="#2e2e4e", edgecolor=grid_color, labelcolor=text_color)

    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, dpi=150, facecolor=bg_color)
        print(f"[SAVED] {save_path}")
    plt.show()

# ─────────────────────────────────────────────
#Bar Chart — Hits vs Misses
# ─────────────────────────────────────────────
def plot_hits_misses(df, fixed_size, save_path=None):
    subset     = df[df["CacheSize"] == fixed_size].reset_index(drop=True)
    algorithms = subset["Algorithm"].tolist()
    x          = np.arange(len(algorithms))
    width      = 0.35

    fig, ax = make_figure(figsize=(9, 5))

    hit_colors = [ALGO_COLORS.get(a, "#98FF98") for a in algorithms]

    bars1 = ax.bar(x - width/2, subset["Hits"].values,   width,
                   label="Hits",   color=hit_colors, alpha=0.9,
                   edgecolor=bg_color, linewidth=0.8)
    bars2 = ax.bar(x + width/2, subset["Misses"].values, width,
                   label="Misses", color="#ff6b6b",  alpha=0.75,
                   edgecolor=bg_color, linewidth=0.8)

    ax.set_title(f"Hits vs Misses  (Cache Size = {fixed_size})",
                 fontsize=14, fontweight='bold', color=text_color)
    ax.set_xlabel("Algorithm", color=text_color)
    ax.set_ylabel("Count", color=text_color)
    ax.set_xticks(x)
    ax.set_xticklabels(algorithms, color=text_color, fontsize=11)
    ax.tick_params(colors=text_color)
    ax.legend(fontsize=10, facecolor="#2e2e4e", edgecolor=grid_color, labelcolor=text_color)

    for bar in list(bars1) + list(bars2):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 0.3,
            str(int(bar.get_height())),
            ha='center', va='bottom',
            color=text_color, fontsize=9, fontweight='bold'
        )

    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, dpi=150, facecolor=bg_color)
        print(f"[SAVED] {save_path}")
    plt.show()



# Heatmap

def plot_heatmap(df, save_path=None):
    pivot  = df.pivot(index="Algorithm", columns="CacheSize", values="HitRatio")
    matrix = pivot.values

    fig, ax = make_figure(figsize=(10, 4))

    theme_cmap = LinearSegmentedColormap.from_list(
        "theme", [bg_color, "#1f4068", "#8ecae6", "#98FF98"]
    )
    im = ax.imshow(matrix, cmap=theme_cmap, aspect="auto", vmin=0, vmax=100)

    ax.set_xticks(np.arange(len(pivot.columns)))
    ax.set_yticks(np.arange(len(pivot.index)))
    ax.set_xticklabels([f"Size {c}" for c in pivot.columns], color=text_color, fontsize=10)
    ax.set_yticklabels(pivot.index.tolist(), color=text_color, fontsize=10)
    ax.tick_params(colors=text_color)

    for i in range(matrix.shape[0]):
        for j in range(matrix.shape[1]):
            val = matrix[i, j]
            ctxt = "#1a1a2e" if val > 55 else text_color
            ax.text(j, i, f"{val:.1f}%", ha="center", va="center",
                    color=ctxt, fontsize=9, fontweight='bold')

    cbar = plt.colorbar(im, ax=ax)
    cbar.set_label("Hit Ratio (%)", color=text_color, fontsize=10)
    cbar.ax.tick_params(colors=text_color)

    ax.set_title("Hit Ratio Heatmap  (Algorithm × Cache Size)",
                 fontsize=13, fontweight='bold', color=text_color)
    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, dpi=150, facecolor=bg_color)
        print(f"[SAVED] {save_path}")
    plt.show()



#Pie Chart

def plot_best_algo_pie(df, save_path=None):
    best       = df.loc[df.groupby("CacheSize")["HitRatio"].idxmax(), "Algorithm"]
    win_counts = best.value_counts()
    colors     = [ALGO_COLORS.get(a, PALETTE[i % len(PALETTE)])
                  for i, a in enumerate(win_counts.index)]

    fig, ax = plt.subplots(figsize=(6, 6), facecolor=bg_color)
    ax.set_facecolor(bg_color)

    wedges, texts, autotexts = ax.pie(
        win_counts.values, labels=win_counts.index,
        autopct="%1.1f%%", startangle=140, colors=colors,
        wedgeprops=dict(edgecolor=bg_color, linewidth=2)
    )
    for t in texts:
        t.set_color(text_color); t.set_fontsize(11)
    for at in autotexts:
        at.set_color("#1a1a2e"); at.set_fontweight('bold'); at.set_fontsize(10)

    ax.set_title("Best Algorithm Win Distribution",
                 fontsize=13, fontweight='bold', color=text_color)
    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, dpi=150, facecolor=bg_color)
        print(f"[SAVED] {save_path}")
    plt.show()



# All 4 in one figure

def plot_dashboard(df, fixed_size, save_path=None):
    fig = plt.figure(figsize=(16, 10), facecolor=bg_color)
    fig.suptitle("Cache Algorithm Simulator — Dashboard",
                 fontsize=17, fontweight='bold', color=text_color, y=0.98)

    gs = gridspec.GridSpec(2, 2, figure=fig, hspace=0.42, wspace=0.35)
    algorithms = df["Algorithm"].unique()
    markers    = ['o', 's', '^', 'D']

    # Line chart
    ax1 = fig.add_subplot(gs[0, 0])
    ax1.set_facecolor(bg_color)
    for i, algo in enumerate(algorithms):
        subset = df[df["Algorithm"] == algo]
        color  = ALGO_COLORS.get(algo, PALETTE[i % len(PALETTE)])
        ax1.plot(subset["CacheSize"], subset["HitRatio"],
                 marker=markers[i % len(markers)], label=algo,
                 color=color, linewidth=2.2, markersize=7,
                 markerfacecolor=color, markeredgecolor=bg_color, markeredgewidth=1.2)
    ax1.set_title("Hit Ratio vs Cache Size", color=text_color, fontsize=11, fontweight='bold')
    ax1.set_xlabel("Cache Size", color=text_color)
    ax1.set_ylabel("Hit Ratio (%)", color=text_color)
    ax1.tick_params(colors=text_color)
    ax1.grid(True, linestyle='--', linewidth=0.5, color=grid_color, alpha=0.7)
    ax1.legend(fontsize=9, facecolor="#2e2e4e", edgecolor=grid_color, labelcolor=text_color)
    for spine in ax1.spines.values(): spine.set_edgecolor(grid_color)

    # Bar chart
    ax2 = fig.add_subplot(gs[0, 1])
    ax2.set_facecolor(bg_color)
    sub2      = df[df["CacheSize"] == fixed_size].reset_index(drop=True)
    algo_list = sub2["Algorithm"].tolist()
    x         = np.arange(len(algo_list))
    width     = 0.35
    hc        = [ALGO_COLORS.get(a, "#98FF98") for a in algo_list]
    ax2.bar(x - width/2, sub2["Hits"].values,   width, label="Hits",
            color=hc, alpha=0.9, edgecolor=bg_color)
    ax2.bar(x + width/2, sub2["Misses"].values, width, label="Misses",
            color="#ff6b6b", alpha=0.75, edgecolor=bg_color)
    ax2.set_title(f"Hits vs Misses (Size={fixed_size})", color=text_color, fontsize=11, fontweight='bold')
    ax2.set_xticks(x)
    ax2.set_xticklabels(algo_list, color=text_color)
    ax2.tick_params(colors=text_color)
    ax2.set_xlabel("Algorithm", color=text_color)
    ax2.set_ylabel("Count", color=text_color)
    ax2.grid(axis='y', linestyle='--', linewidth=0.5, color=grid_color, alpha=0.7)
    ax2.legend(fontsize=9, facecolor="#2e2e4e", edgecolor=grid_color, labelcolor=text_color)
    for spine in ax2.spines.values(): spine.set_edgecolor(grid_color)

    #  Heatmap
    ax3 = fig.add_subplot(gs[1, 0])
    ax3.set_facecolor(bg_color)
    theme_cmap = LinearSegmentedColormap.from_list(
        "theme", [bg_color, "#1f4068", "#8ecae6", "#98FF98"]
    )
    pivot  = df.pivot(index="Algorithm", columns="CacheSize", values="HitRatio")
    matrix = pivot.values
    im     = ax3.imshow(matrix, cmap=theme_cmap, aspect="auto", vmin=0, vmax=100)
    ax3.set_xticks(np.arange(len(pivot.columns)))
    ax3.set_yticks(np.arange(len(pivot.index)))
    ax3.set_xticklabels([f"S{c}" for c in pivot.columns], color=text_color, fontsize=9)
    ax3.set_yticklabels(pivot.index.tolist(), color=text_color, fontsize=9)
    ax3.tick_params(colors=text_color)
    for i in range(matrix.shape[0]):
        for j in range(matrix.shape[1]):
            val  = matrix[i, j]
            ctxt = "#1a1a2e" if val > 55 else text_color
            ax3.text(j, i, f"{val:.0f}%", ha="center", va="center",
                     color=ctxt, fontsize=8, fontweight='bold')
    cbar = fig.colorbar(im, ax=ax3)
    cbar.ax.tick_params(colors=text_color)
    cbar.set_label("Hit %", color=text_color, fontsize=9)
    ax3.set_title("Hit Ratio Heatmap", color=text_color, fontsize=11, fontweight='bold')
    for spine in ax3.spines.values(): spine.set_edgecolor(grid_color)

    # Pie chart
    ax4 = fig.add_subplot(gs[1, 1])
    ax4.set_facecolor(bg_color)
    best       = df.loc[df.groupby("CacheSize")["HitRatio"].idxmax(), "Algorithm"]
    win_counts = best.value_counts()
    cpie       = [ALGO_COLORS.get(a, PALETTE[i % len(PALETTE)])
                  for i, a in enumerate(win_counts.index)]
    wedges, texts, autotexts = ax4.pie(
        win_counts.values, labels=win_counts.index,
        autopct="%1.1f%%", startangle=140, colors=cpie,
        wedgeprops=dict(edgecolor=bg_color, linewidth=2)
    )
    for t in texts:  t.set_color(text_color); t.set_fontsize(10)
    for at in autotexts: at.set_color("#1a1a2e"); at.set_fontweight('bold'); at.set_fontsize(9)
    ax4.set_title("Best Algorithm Wins", color=text_color, fontsize=11, fontweight='bold')

    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, dpi=150, facecolor=bg_color)
        print(f"[SAVED] Dashboard → {save_path}")
    plt.show()

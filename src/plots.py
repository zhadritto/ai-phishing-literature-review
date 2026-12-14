"""Two print-ready charts, no network or GUI required."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

NAVY, TEAL, RUST = "#18324B", "#04796F", "#AB492C"


def draw(results, folder):
    folder.mkdir(exist_ok=True, parents=True)
    for key in ("confidence", "baselines"):
        rows = results[key]
        fig, ax = plt.subplots(figsize=(6.2, 3.35), layout="constrained")
        labels = [r["level"].capitalize() if key == "confidence" else r["method"] for r in rows]
        for shift, field, color in [(-.18, "accuracy", NAVY), (.18, "balanced_accuracy", TEAL)]:
            bars = ax.barh([i+shift for i in range(3)], [r[field] for r in rows],
                           height=.31, color=color, label=field.replace("_", " ").capitalize())
            ax.bar_label(bars, fmt="%.2f", padding=4, fontsize=10)
        ax.set(yticks=range(3), yticklabels=labels, xlim=(0, 101), xlabel="Percent")
        ax.invert_yaxis()
        ax.spines[:].set_visible(False)
        ax.tick_params(length=0, pad=6)
        ax.legend(loc="lower center", bbox_to_anchor=(.5, 1), ncol=2, frameon=False)
        for ext in ["pdf", "png"]:
            fig.savefig(folder / f"{key}.{ext}", dpi=240,
                        metadata={"CreationDate": None} if ext == "pdf" else {})
        plt.close(fig)

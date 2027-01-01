"""Draw docs/clipping.png for the README from demo 04's own results.

    pip install matplotlib
    python tools/plot_demo.py
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "demos" / "04_clipping_amplifier" / "plot_data.raw"


def read_raw(path):
    """Return {variable name: values} from an ASCII ngspice raw file."""
    head, body = path.read_text().split("Values:", 1)
    lines = head.split("Variables:\n", 1)[1].strip().splitlines()
    names = [line.split()[1] for line in lines]
    step = len(names) + 1
    numbers = body.split()
    return {name: [float(v) for v in numbers[i + 1::step]]
            for i, name in enumerate(names)}


def main():
    """Plot the last two periods of the amplifier's output."""
    data = read_raw(RAW)
    time = [t * 1000 for t in data["time"]]
    low = min(data["v(collector)"])
    fig, ax = plt.subplots(figsize=(9, 3.6), dpi=150)
    ax.plot(time, data["v(collector)"], color="#0b7a5c", linewidth=2.2)
    ax.axhline(low, color="#c2410c", linewidth=1, linestyle="--")
    ax.set_xlim(time[-1] - 2, time[-1])
    ax.set_xlabel("time (ms)")
    ax.set_ylabel("v(collector) (V)")
    ax.set_title("ngspice: exit 0.   Simulation Doctor: SD-H04, "
                 "28% distortion, flattened at the bottom",
                 loc="left", fontsize=10.5)
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(alpha=.25)
    fig.tight_layout()
    fig.savefig(ROOT / "docs" / "clipping.png")


if __name__ == "__main__":
    main()

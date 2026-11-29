"""Small inline SVG charts for the app: a multi-series line chart and a sparkline. No library.

Marks follow the data-viz rules: 2px lines with round joins, markers of radius 4 with a 2px
surface ring, hairline solid gridlines, one y axis, a legend for two or more series, selective
direct end labels, and a tooltip on every marker. Colours are CSS classes (`.s1` to `.s4`) so the
page's light and dark palettes apply; text never wears a series colour.
"""

from __future__ import annotations

from html import escape

W, H = 760, 230
PAD_L, PAD_R, PAD_T, PAD_B = 36, 110, 16, 30


def line_chart(
    series: list[dict],
    *,
    y_max: float,
    x_labels: list[str],
    y_ticks: list[float] | None = None,
    markers: list[int] | None = None,
    marker_label: str = "grader changed",
    title: str = "",
) -> str:
    """series: [{"name": str, "slot": 1..4, "values": [float | None, ...]}], one value per x."""
    n = len(x_labels)
    if n == 0 or not series:
        return ""
    plot_w, plot_h = W - PAD_L - PAD_R, H - PAD_T - PAD_B

    def x_of(i: int) -> float:
        return PAD_L + (plot_w * (i + 0.5) / n if n > 1 else plot_w / 2)

    def y_of(v: float) -> float:
        return PAD_T + plot_h * (1 - (v / y_max if y_max else 0))

    out = [
        f'<svg class="chart" viewBox="0 0 {W} {H}" width="100%" role="img" '
        f'aria-label="{escape(title)}">'
    ]
    for t in y_ticks or [0, y_max / 2, y_max]:
        y = y_of(t)
        out.append(f'<line class="grid" x1="{PAD_L}" y1="{y:.1f}" x2="{W - PAD_R}" y2="{y:.1f}"/>')
        out.append(
            f'<text class="tick" x="{PAD_L - 6}" y="{y + 4:.1f}" text-anchor="end">{t:g}</text>'
        )
    step = max(1, n // 8)
    for i in range(0, n, step):
        out.append(
            f'<text class="tick" x="{x_of(i):.1f}" y="{H - 8}" text-anchor="middle">'
            f"{escape(x_labels[i])}</text>"
        )
    for i in markers or []:
        if 0 <= i < n:
            x = x_of(i)
            out.append(
                f'<line class="marker-line" x1="{x:.1f}" y1="{PAD_T}" '
                f'x2="{x:.1f}" y2="{PAD_T + plot_h}">'
                f"<title>{escape(marker_label)} at {escape(x_labels[i])}</title></line>"
            )
    for s in series:
        slot = int(s.get("slot", 1))
        pts = [(x_of(i), y_of(v)) for i, v in enumerate(s["values"]) if v is not None]
        if not pts:
            continue
        d = " ".join(f"{'M' if j == 0 else 'L'}{x:.1f} {y:.1f}" for j, (x, y) in enumerate(pts))
        out.append(f'<path class="line s{slot}" d="{d}"/>')
        for i, v in enumerate(s["values"]):
            if v is None:
                continue
            out.append(
                f'<circle class="dot s{slot}" cx="{x_of(i):.1f}" cy="{y_of(v):.1f}" r="4">'
                f"<title>{escape(s['name'])}: {v:g} ({escape(x_labels[i])})</title></circle>"
            )
        lx, ly = pts[-1]
        out.append(
            f'<text class="end-label" x="{lx + 8:.1f}" y="{ly + 4:.1f}">{escape(s["name"])}</text>'
        )
    if len(series) >= 2:
        lx = PAD_L
        for s in series:
            slot = int(s.get("slot", 1))
            out.append(
                f'<rect class="swatch s{slot}" x="{lx}" y="{H - 24}" '
                'width="10" height="10" rx="2"/>'
            )
            out.append(
                f'<text class="legend" x="{lx + 14}" y="{H - 15}">{escape(s["name"])}</text>'
            )
            lx += 14 + 7 * len(s["name"]) + 16
    out.append("</svg>")
    return "".join(out)


def sparkline(values: list[float], *, width: int = 220, height: int = 36, label: str = "") -> str:
    if not values:
        return ""
    top = max(values) or 1.0
    n = len(values)
    bar_w = width / n
    out = [
        f'<svg class="spark" viewBox="0 0 {width} {height}" width="{width}" '
        f'height="{height}" role="img" aria-label="{escape(label)}">'
    ]
    for i, v in enumerate(values):
        h = (v / top) * (height - 4) if top else 0
        x = i * bar_w + 1
        out.append(
            f'<rect class="bar" x="{x:.1f}" y="{height - h:.1f}" '
            f'width="{max(1.0, bar_w - 2):.1f}" height="{h:.1f}" rx="1">'
            f"<title>day {i + 1}: {v:g} min</title></rect>"
        )
    out.append("</svg>")
    return "".join(out)

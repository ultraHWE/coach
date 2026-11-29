# Rubric

Four axes, each 0–3. The grader never scores an axis; `coach score` computes every number below from the grader's criterion-level marks. The rubric version is recorded in each attempt (`rubric_version`), so editing this file never rewrites past grades.

**rubric_version: 1**

## Axes

| Axis | Definition | 0 | 3 |
| --- | --- | --- | --- |
| Accuracy | No incorrect statements | a confident wrong statement on a key point, or a must_not hit | every key point present or correctly simplified, no must_not hits |
| Mechanism depth | Explains how and why, not just what | names only | step-by-step mechanism with causes |
| Structure and clarity | Logical order, precise terms, no padding | disordered or padded | each idea follows from the last; precise terms; concise |
| Transfer | Uses related concepts; handles what-if changes | no connection, what-if unanswered | connects to prerequisites or neighbours correctly; predicts the what-if |

## How marks become scores

Each criterion carries axis weights, e.g. `axes: {accuracy: 1, mechanism: 1}`. For each axis:

```
present = 1.0, partial = 0.5, absent = 0.0
axis_fraction = Σ(mark_value × weight) / Σ(weight)   over criteria with a weight on that axis
axis_score    = round(3 × axis_fraction)             (0–3)
```

Overrides, applied after the formula:

- Any `must_not_hits` → Accuracy capped at 1.
- Any gap with `confident_wrong: true` → Accuracy capped at 1.
- Any `communication` gap → Structure capped at 2.
- Grader consensus below the threshold in `config/coach.yaml` → `low_confidence: true`; scores are still computed but shown with that flag.

Overall grade (used only for the FSRS rating):

```
overall = (2 × accuracy + mechanism + structure + transfer) / 15     (0–1)
```

## Thresholds (defaults in `config/coach.yaml`)

| Outcome | Condition | FSRS rating |
| --- | --- | --- |
| Fail | overall < 0.45, or Accuracy ≤ 1 | Again |
| Pass with gaps | 0.45 ≤ overall < 0.70 | Hard |
| Solid | 0.70 ≤ overall < 0.90 | Good |
| Complete | overall ≥ 0.90 and no probe revealed a gap | Easy |

Assisted attempts (learn step, "show me the answer", guided Compare) are graded and stored but never produce an FSRS rating.

## Style weights (Assess mode)

Styles change the weights in the overall formula, not the marks:

- Understanding: as above.
- First principles: `(2 × accuracy + 2 × mechanism + structure + 2 × transfer) / 21`; any criterion marked `recited` by the prober's note counts as `partial` at most.
- Interview: `(accuracy + mechanism + 2 × structure + 2 × transfer) / 18`, reported as strong / mixed / weak per axis (3, 2, ≤1) rather than a number.

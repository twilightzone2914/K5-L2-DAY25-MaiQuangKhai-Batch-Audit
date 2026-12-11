"""Run box rules and lot rules over a group's six lots, then write batch_report.json.

    python src/batch_checks.py data --out ket-qua/batch_report.json --flags ket-qua/flags.csv
    python src/batch_checks.py data --fixed ket-qua --out ket-qua/batch_report_sau_sua.json

`data` holds lo1 … lo6 from the coach's zip, each with prelabel.json and lidar/<frame>.bin.
With --fixed DIR, a lot whose DIR/lo<n>_fixed.json exists is read from that file instead.

Two kinds of rules, found by name:
  rule_*(box, ctx)        -> list of E codes for one box
  batch_rule_*(lot, ctx)  -> {"flag": bool, "type": "L-…", "evidence": {...}} for a whole lot
`lot` is the list of every box in the lot (all frames). `ctx` gives ctx.points_in(box),
ctx.ground_z(box) and ctx.neighbors(box, r), each read from the frame the box belongs to.
The starter ships three box rules from Day 24 and ONE lot rule (median box base per class).
The other lot rules, and the thresholds, are the group's work: write them from audit_plan.md.
"""

import argparse
import csv
import json
import math
from pathlib import Path
import re
import statistics
import sys

import numpy as np

# Table 4.3: (min, max) of length, width, height in metres
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}
# Median box base (z - h/2) per class over the VF reference labels, in metres
REF_BASE = {"Car": -1.74, "Truck": -1.65, "Bus": -1.73, "Cyclist": -1.56, "Pedestrian": -1.46}
LOT_TYPES = ("L-YAW", "L-SIZE", "L-Z", "L-XY", "L-OTHER", "L-NONE")
MAX_RANGE = 50.0


class LotContext:
    """Point clouds and boxes of one lot. Every method takes a box and uses that box's frame."""

    def __init__(self, lot_dir, boxes):
        self.lot_dir = Path(lot_dir)
        self.by_frame = {}
        for box in boxes:
            self.by_frame.setdefault(box["frame"], []).append(box)
        self._points = {}

    def points(self, frame):
        if frame not in self._points:
            path = self.lot_dir / "lidar" / f"{frame}.bin"
            if not path.is_file() or not path.stat().st_size or path.stat().st_size % 16:
                raise ValueError(f"{path}: thiếu hoặc sai kích thước BIN (float32 x 4)")
            self._points[frame] = np.fromfile(path, dtype="<f4").reshape(-1, 4)
        return self._points[frame]

    def footprint(self, box):
        pts = self.points(box["frame"])
        dx, dy = pts[:, 0] - box["x"], pts[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return pts, abs(c * dx + s * dy), abs(-s * dx + c * dy)

    def points_in(self, box):
        pts, u, v = self.footprint(box)
        return pts[(u <= box["l"] / 2) & (v <= box["w"] / 2) & (abs(pts[:, 2] - box["z"]) <= box["h"] / 2)]

    def ground_z(self, box):
        """5th percentile of the ring 0–4 m around the footprint, or None when the ring is too sparse."""
        pts, u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = pts[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
        if len(z) < 12:
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            return None
        return ground

    def neighbors(self, box, radius):
        return [o for o in self.by_frame.get(box["frame"], ()) if o is not box
                and math.hypot(o["x"] - box["x"], o["y"] - box["y"]) <= radius]


def base(box):
    return box["z"] - box["h"] / 2


# ---- Box rules (Day 24). Each returns a list of E codes. ----

def rule_base(box, ctx):
    ground = ctx.ground_z(box)
    return ["E2"] if ground is not None and abs(base(box) - ground) > 0.3 else []


def rule_size(box, ctx):
    bounds = [(low * 0.85, high * 1.15) for low, high in SIZES[box["label"]]]
    return ["E3"] if any(not low <= box[k] <= high for k, (low, high) in zip("lwh", bounds)) else []


def rule_points(box, ctx):
    # Few points are a reason to look for E6, but a real object far away or occluded also has few.
    return ["E6"] if len(ctx.points_in(box)) < 5 else []


# ---- Lot rules. Each returns {"flag", "type", "evidence"}. ----

def _median_or_none(values):
    return round(statistics.median(values), 3) if values else None


def batch_rule_base(lot, ctx):
    """Median box base per class against REF_BASE and local ground_z (<30 m)."""
    evidence, flag = {}, False
    for cls, ref in REF_BASE.items():
        group = [b for b in lot if b["label"] == cls]
        if len(group) < 5:
            continue
        values = [base(b) for b in group]
        median = round(statistics.median(values), 3)
        gaps = [base(b) - gz for b in group
                if math.hypot(b["x"], b["y"]) < 30.0 and (gz := ctx.ground_z(b)) is not None]
        med_gap = _median_or_none(gaps)
        e2_rate = round(sum("E2" in rule_base(b, ctx) for b in group) / len(group), 3)
        key = cls.lower()
        evidence[f"median_base_{key}"] = median
        evidence[f"n_{key}"] = len(values)
        evidence[f"e2_rate_{key}"] = e2_rate
        if med_gap is not None:
            evidence[f"median_ground_gap_{key}"] = med_gap
            evidence[f"n_ground_{key}"] = len(gaps)
        ref_bad = abs(median - ref) > 0.25
        gap_bad = med_gap is not None and abs(med_gap) > 0.25
        if ref_bad and (med_gap is None or gap_bad):
            flag = True
            evidence[f"ref_{key}"] = ref
    return {"flag": flag, "type": "L-Z" if flag else "L-NONE", "evidence": evidence}


def batch_rule_size(lot, ctx):
    """Median (l, w, h) and Table 4.3 in-range rate per class."""
    evidence, flag = {}, False
    for cls, bounds in SIZES.items():
        group = [b for b in lot if b["label"] == cls]
        if len(group) < 5:
            continue
        key = cls.lower()
        meds = tuple(round(statistics.median(b[k] for b in group), 3) for k in "lwh")
        inside = sum(all(low <= b[k] <= high for k, (low, high) in zip("lwh", bounds)) for b in group)
        rate = round(inside / len(group), 3)
        e3_rate = round(sum("E3" in rule_size(b, ctx) for b in group) / len(group), 3)
        evidence[f"n_{key}"] = len(group)
        evidence[f"median_lwh_{key}"] = list(meds)
        evidence[f"in_table_4_3_{key}"] = rate
        evidence[f"e3_rate_{key}"] = e3_rate
        out_of_bounds = any(not (low <= val <= high) for val, (low, high) in zip(meds, bounds))
        if len(group) >= 15 and (out_of_bounds or rate < 0.25):
            flag = True
    return {"flag": flag, "type": "L-SIZE" if flag else "L-NONE", "evidence": evidence}


def batch_rule_xy(lot, ctx):
    """Directional median (dx, dy) between box center and interior LiDAR points (<30 m, >=20 pts)."""
    evidence, flag = {}, False
    for cls in SIZES:
        all_cls = [b for b in lot if b["label"] == cls]
        if len(all_cls) < 5:
            continue
        key = cls.lower()
        evidence[f"e6_rate_{key}"] = round(sum("E6" in rule_points(b, ctx) for b in all_cls) / len(all_cls), 3)
        dxs, dys = [], []
        for b in all_cls:
            if math.hypot(b["x"], b["y"]) >= 30.0:
                continue
            pts = ctx.points_in(b)
            if len(pts) < 20:
                continue
            dxs.append(b["x"] - float(np.mean(pts[:, 0])))
            dys.append(b["y"] - float(np.mean(pts[:, 1])))
        if len(dxs) < 5:
            continue
        mdx = round(statistics.median(dxs), 3)
        mdy = round(statistics.median(dys), 3)
        shift = round(math.hypot(mdx, mdy), 3)
        evidence[f"n_xy_{key}"] = len(dxs)
        evidence[f"median_dx_dy_{key}"] = [mdx, mdy]
        evidence[f"shift_xy_{key}"] = shift
        if shift > 0.25:
            flag = True
    return {"flag": flag, "type": "L-XY" if flag else "L-NONE", "evidence": evidence}


def batch_rule_yaw(lot, ctx):
    """Cyclist opposite-yaw (>135 deg) rate vs nearest Car within 8 m, and length < width rate."""
    evidence, flag = {}, False
    pairs, opposite = 0, 0
    for b in lot:
        if b["label"] != "Cyclist":
            continue
        cars = [o for o in ctx.neighbors(b, 8.0) if o["label"] == "Car"]
        if not cars:
            continue
        nearest = min(cars, key=lambda c: math.hypot(c["x"] - b["x"], c["y"] - b["y"]))
        diff = abs((b["yaw"] - nearest["yaw"] + math.pi) % math.tau - math.pi)
        pairs += 1
        if math.degrees(diff) > 135.0:
            opposite += 1
    if pairs >= 5:
        rate = round(opposite / pairs, 3)
        evidence["cyclist_car_pairs_8m"] = pairs
        evidence["cyclist_opposite_yaw_rate"] = rate
        if rate > 0.25:
            flag = True
    for cls in ("Car", "Truck", "Bus", "Cyclist"):
        group = [b for b in lot if b["label"] == cls]
        if len(group) < 5:
            continue
        ltw = round(sum(b["l"] < b["w"] for b in group) / len(group), 3)
        if ltw > 0:
            evidence[f"l_lt_w_rate_{cls.lower()}"] = ltw
        if ltw > 0.05:
            flag = True
    return {"flag": flag, "type": "L-YAW" if flag else "L-NONE", "evidence": evidence}


def read_lot(path):
    """Boxes of one lot file. box_id is p<n>, the box's position in its frame, as prelabel.py push and to-csv use."""
    doc = json.loads(Path(path).read_text(encoding="utf-8"))
    boxes = []
    for frame, items in sorted(doc["frames"].items()):
        if re.fullmatch(r"s\d{2}f\d{2}", frame) is None:
            raise ValueError(f"{path}: tên frame không đúng dạng sSSfII: {frame}")
        for n, raw in enumerate(items, 1):
            box = {k: float(raw[src]) for k, src in
                   (("x", "x"), ("y", "y"), ("z", "z"), ("l", "length"), ("w", "width"), ("h", "height"))}
            box["yaw"] = float(raw["yaw"]) % math.tau
            if not all(map(math.isfinite, box.values())) or min(box["l"], box["w"], box["h"]) <= 0:
                raise ValueError(f"{path} frame {frame} hộp {n}: số không hữu hạn hoặc kích thước <= 0")
            if raw["label"] not in SIZES:
                raise ValueError(f"{path} frame {frame} hộp {n}: lớp lạ {raw['label']!r}")
            if math.hypot(box["x"], box["y"]) > MAX_RANGE:
                continue
            boxes.append(dict(box, frame=frame, label=raw["label"], score=raw.get("score"),
                              box_id=f"p{n}"))
    return boxes


def find_lots(data_dir, fixed_dir=None):
    lots = {}
    for lot_dir in sorted(Path(data_dir).glob("lo*"), key=lambda p: (len(p.name), p.name)):
        if re.fullmatch(r"lo\d+", lot_dir.name) and (lot_dir / "prelabel.json").is_file():
            fixed = Path(fixed_dir) / f"{lot_dir.name}_fixed.json" if fixed_dir else None
            lots[lot_dir.name] = (lot_dir, fixed if fixed and fixed.is_file() else lot_dir / "prelabel.json")
    if not lots:
        raise ValueError(f"{data_dir}: không thấy lo<n>/prelabel.json")
    return lots


def class_table(name, boxes):
    rows = []
    for cls in SIZES:
        group = [b for b in boxes if b["label"] == cls]
        if not group:
            continue
        med = {k: statistics.median(b[k] for b in group) for k in "lwh"}
        inside = sum(all(low <= b[k] <= high for k, (low, high) in zip("lwh", SIZES[cls])) for b in group)
        rows.append((name, cls, len(group), *(round(med[k], 2) for k in "lwh"),
                     round(inside / len(group), 2), round(statistics.median(base(b) for b in group), 2)))
    return rows



def class_statistics(boxes, ctx, flags):
    """Keep measurements even for unflagged rules and classes below the decision sample size."""
    raised = {}
    for _, frame, ident, _, code, _ in flags:
        raised.setdefault((frame, ident), set()).add(code)

    def rates(group):
        return {code: round(sum(code in raised.get((b["frame"], b["box_id"]), ())
                                for b in group) / len(group), 3) if group else None
                for code in ("E2", "E3", "E6")}

    result = {}
    for cls, bounds in SIZES.items():
        group = [b for b in boxes if b["label"] == cls]
        if not group:
            continue
        near = [b for b in group if math.hypot(b["x"], b["y"]) < 30.0]
        far = [b for b in group if math.hypot(b["x"], b["y"]) >= 30.0]
        gaps, dxs, dys, counts = [], [], [], []
        for b in group:
            pts = ctx.points_in(b)
            counts.append(len(pts))
            if math.hypot(b["x"], b["y"]) >= 30.0:
                continue
            ground = ctx.ground_z(b)
            if ground is not None:
                gaps.append(base(b) - ground)
            if len(pts) >= 20:
                dxs.append(b["x"] - float(np.mean(pts[:, 0])))
                dys.append(b["y"] - float(np.mean(pts[:, 1])))
        dx, dy = _median_or_none(dxs), _median_or_none(dys)
        pairs = opposite = 0
        if cls == "Cyclist":
            for b in group:
                cars = [o for o in ctx.neighbors(b, 8.0) if o["label"] == "Car"]
                if not cars:
                    continue
                car = min(cars, key=lambda o: math.hypot(o["x"] - b["x"], o["y"] - b["y"]))
                diff = abs((b["yaw"] - car["yaw"] + math.pi) % math.tau - math.pi)
                pairs += 1
                opposite += math.degrees(diff) > 135.0
        result[cls] = {
            "n": len(group), "n_near": len(near), "n_far": len(far),
            "median_lwh": [_median_or_none([b[k] for b in group]) for k in "lwh"],
            "table_4_3_lwh": bounds,
            "in_table_4_3_rate": round(sum(all(lo <= b[k] <= hi for k, (lo, hi)
                                                  in zip("lwh", bounds)) for b in group) / len(group), 3),
            "median_base": _median_or_none([base(b) for b in group]),
            "reference_base": REF_BASE[cls],
            "median_ground_gap": _median_or_none(gaps), "n_ground": len(gaps),
            "median_points_in": _median_or_none(counts),
            "median_dx_dy": [dx, dy], "n_xy": len(dxs),
            "shift_xy": round(math.hypot(dx, dy), 3) if dx is not None else None,
            "l_lt_w_rate": round(sum(b["l"] < b["w"] for b in group) / len(group), 3),
            "cyclist_car_pairs_8m": pairs if cls == "Cyclist" else None,
            "cyclist_opposite_pairs": opposite if cls == "Cyclist" else None,
            "cyclist_opposite_yaw_rate": round(opposite / pairs, 3) if pairs else None,
            "error_rates": rates(group), "error_rates_near": rates(near), "error_rates_far": rates(far),
        }
    return result


def compare_other_lots(statistics_by_lot):
    """Compare equal-weight lot medians of the same class; peers are not verified ground truth."""
    comparisons = {}
    for name, classes in statistics_by_lot.items():
        comparisons[name] = {}
        for cls, measured in classes.items():
            peers = {other: values[cls] for other, values in statistics_by_lot.items()
                     if other != name and cls in values and values[cls]["n"] >= 5}
            reference = {}
            for metric in ("median_base", "median_ground_gap", "shift_xy", "in_table_4_3_rate",
                           "cyclist_opposite_yaw_rate"):
                values = [v[metric] for v in peers.values() if v[metric] is not None]
                reference[metric] = _median_or_none(values)
            peer_lwh = [_median_or_none([v["median_lwh"][i] for v in peers.values()]) for i in range(3)]
            reference["median_lwh"] = peer_lwh
            comparisons[name][cls] = {
                "peer_lots": list(peers), "peer_medians": reference,
                "size_delta_percent": [round(100 * (value / ref - 1), 2) if ref else None
                                       for value, ref in zip(measured["median_lwh"], peer_lwh)],
            }
    return comparisons


def run(lots):
    box_rules = [(n, f) for n, f in globals().items() if n.startswith("rule_") and callable(f)]
    lot_rules = [(n, f) for n, f in globals().items() if n.startswith("batch_rule_") and callable(f)]
    report, flags, table = [], [], []
    statistics_by_lot = {}
    for name, (lot_dir, path) in lots.items():
        boxes = read_lot(path)
        ctx = LotContext(lot_dir, boxes)
        lot_flags = []
        for box in boxes:
            for rule_name, rule in box_rules:
                lot_flags.extend((name, box["frame"], box["box_id"], box["label"], code, rule_name)
                                 for code in rule(box, ctx))
        flags.extend(lot_flags)
        statistics_by_lot[name] = class_statistics(boxes, ctx, lot_flags)
        entries = []
        for rule_name, rule in lot_rules:
            result = rule(boxes, ctx)
            if result.get("type") not in LOT_TYPES or not isinstance(result.get("evidence", {}), dict):
                raise ValueError(f"{rule_name} trả type ngoài {LOT_TYPES} hoặc evidence không phải dict")
            if result.get("flag"):
                entries.append({"lot": name, "flag": True, "type": result["type"],
                                "evidence": result.get("evidence", {}), "rule": rule_name})
        report.extend(entries or [{"lot": name, "flag": False, "type": "L-NONE", "evidence": {}}])
        table.extend(class_table(name, boxes))
    comparisons = compare_other_lots(statistics_by_lot)
    for name, stats in statistics_by_lot.items():
        # Attach the complete measurements once per lot, preserving the existing alert entries.
        entry = next(e for e in report if e["lot"] == name)
        entry["evidence"]["class_statistics"] = stats
        entry["evidence"]["comparison_other_lots"] = comparisons[name]
    return report, flags, table


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("data", type=Path, help="thư mục chứa lo1 … lo6")
    parser.add_argument("--fixed", type=Path, help="thư mục có lo<n>_fixed.json để dùng thay prelabel.json")
    parser.add_argument("--out", type=Path, default=Path("batch_report.json"))
    parser.add_argument("--flags", type=Path, help="ghi cờ từng box ra CSV")
    args = parser.parse_args()
    try:
        report, flags, table = run(find_lots(args.data, args.fixed))
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(2, f"{exc}\n")
    args.out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if args.flags:
        with args.flags.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            writer.writerow(("lot", "frame", "box_id", "class", "code", "rule"))
            writer.writerows(flags)
    print("lot | class | n | l | w | h | trong_bang_4_3 | base")
    for row in table:
        print(" | ".join(map(str, row)))
    flagged = [f"{e['lot']}:{e['type']}" for e in report if e["flag"]]
    print(f"{len(flags)} cờ box, lô có cờ: {', '.join(flagged) or 'không'} -> {args.out}", file=sys.stderr)


if __name__ == "__main__":
    main()

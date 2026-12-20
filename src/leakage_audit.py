import hashlib
import json
from pathlib import Path

# Change this path later if you download a proxy/Phase 2 YOLO dataset
DATASET_ROOT = Path("datasets/dut_anti_uav")
OUTPUT_REPORT = Path("outputs/phase2_leakage_audit.json")


def md5_file(path: Path) -> str:
    h = hashlib.md5()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)
    return h.hexdigest()


def check_yolo_label(label_path: Path) -> list[str]:
    issues = []
    text = label_path.read_text(encoding="utf-8").strip()
    if not text:
        return [f"Empty label file: {label_path.name}"]

    for line_no, line in enumerate(text.splitlines(), start=1):
        parts = line.split()
        if len(parts) != 5:
            issues.append(f"{label_path.name} line {line_no}: expected 5 values, got {len(parts)}")
            continue
        try:
            cls_id = int(parts[0])
            vals = [float(x) for x in parts[1:]]
        except ValueError:
            issues.append(f"{label_path.name} line {line_no}: non-numeric value")
            continue
        if cls_id < 0 or any(v < 0.0 or v > 1.0 for v in vals):
            issues.append(f"{label_path.name} line {line_no}: out-of-range value ({line})")
    return issues


def run_audit(root: Path) -> dict:
    report = {
        "dataset_root": str(root),
        "dataset_found": root.exists(),
        "splits_checked": [],
        "image_counts": {},
        "missing_labels": [],
        "label_issues": [],
        "cross_split_duplicates": [],
        "leakage_verdict": "",
    }

    if not root.exists():
        report["leakage_verdict"] = (
            "SKIPPED_MISSING_DATA: Authors' exact Phase 1 dataset not present locally; "
            "audit script verified and ready for Phase 2 / proxy dataset."
        )
        return report

    seen_hashes: dict[str, str] = {}
    img_exts = {".jpg", ".jpeg", ".png"}

    for split in ["train", "val", "test"]:
        img_dir = root / "images" / split
        lbl_dir = root / "labels" / split
        if not img_dir.exists():
            continue

        report["splits_checked"].append(split)
        images = [p for p in img_dir.iterdir() if p.suffix.lower() in img_exts]
        report["image_counts"][split] = len(images)

        for img_path in images:
            # 1. Cross-split duplicate check
            digest = md5_file(img_path)
            if digest in seen_hashes and seen_hashes[digest] != split:
                report["cross_split_duplicates"].append(
                    {"file": img_path.name, "splits": [seen_hashes[digest], split], "md5": digest}
                )
            else:
                seen_hashes[digest] = split

            # 2. Label pairing & format check
            lbl_path = lbl_dir / f"{img_path.stem}.txt"
            if not lbl_path.exists():
                report["missing_labels"].append(f"{split}/{img_path.name}")
            else:
                report["label_issues"].extend(check_yolo_label(lbl_path))

    if report["cross_split_duplicates"] or report["missing_labels"] or report["label_issues"]:
        report["leakage_verdict"] = "ISSUES_FOUND: review duplicates, missing labels, or label errors."
    else:
        report["leakage_verdict"] = "PASS: no exact cross-split duplicates or label format errors found."
    return report


if __name__ == "__main__":
    OUTPUT_REPORT.parent.mkdir(parents=True, exist_ok=True)
    result = run_audit(DATASET_ROOT)
    OUTPUT_REPORT.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps(result, indent=2))
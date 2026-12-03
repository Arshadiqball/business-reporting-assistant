"""Render a report from figures the caller has verified."""
from __future__ import annotations

def report(figures: list[dict]) -> dict:
    if not figures:
        raise ValueError("need at least one figure")
    lines = []
    for row in figures:
        if not row.get("verified"):
            raise ValueError(f"{row.get('name', 'figure')} is not verified")
        lines.append(f"{row['name']}: {row['value']} {row.get('unit', '')}".strip())
    return {"lines": lines, "note": "Figures were marked verified by the caller."}

def main() -> None:
    print(report([{"name": "Bookings", "value": 12, "unit": "orders", "verified": True}])["lines"][0])

if __name__ == "__main__":
    main()

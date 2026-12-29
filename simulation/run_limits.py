#!/usr/bin/env python3
"""Write the transmission-limit tables. Does not rerun the honest simulation.

    python simulation/run_limits.py
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from ct2.limits import summarize  # noqa: E402

OUT = os.path.join(HERE, "results", "limits_tables.json")


def main():
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    payload = summarize()
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, indent=2)
        fh.write("\n")
    print(f"wrote {OUT}")
    print(f"canonical cavity R = {payload['geometry']['radius_m']*1e3:.2f} mm, "
          f"h = {payload['geometry']['height_m']*1e3:.2f} mm")
    print(f"repo 1 h bound maps to g_agg = {payload['alp_repo_bound_GeVinv']:.3e} GeV^-1")
    print(f"1 us single-shot SNR at that bound = {payload['single_shot']['amplitude_snr']:.3e}")
    print(f"kbit claim at 1 km = {payload['kbit_claim']['capacity_1km_bps']:.3e} bit/s")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3

from argparse import ArgumentParser, Namespace
import json
import csv


def get_args() -> Namespace:
    ap = ArgumentParser()
    ap.add_argument("-o", "--output", type=str, default="", help="output file name [<input_file>.csv]")
    ap.add_argument("-s", "--sysid", type=str, default="", help="system identifier, eg. gfx1151 or rx7900")
    ap.add_argument("-f", "--force", default=False, action="store_true", help="allow output file overwrite")
    ap.add_argument(nargs=1, dest="file")
    rv = ap.parse_args()
    rv.file = rv.file[0]
    if not rv.output:
        rv.output = rv.file + ".csv"
    return rv


def parse_model_result(d: dict, tps_metric="p95", ttft_metric="p95", duration_metric="p95", sysid="") -> list[dict]:
    rv = []
    for r in d["results"]:
        for s in r["scenarios"]:
            q = {
                "model": d["model"],
                "backend": r["backend"],
                "context": r["ctx_size"],
                "category": s["category"],
                "name": s["name"],
                "duration": s["duration_ms"][duration_metric] / 1000,
                "ttft": s["ttft_ms"][ttft_metric] / 1000,
                "tps": s["tps"][tps_metric],
                "mem_peak": s["memory_peak_gb"],
                "vram_peak": s["vram_peak_gb"],
                "system": sysid,
            }
            rv.append(q)
    return rv


def main() -> None:
    args = get_args()
    all_results = []

    with open(args.file) as ifd:
        benchdata = json.load(ifd)["models"]

    for model_result in benchdata:
        all_results.extend(parse_model_result(model_result, sysid=args.sysid))

    fieldnames = list(all_results[0].keys())

    outmode = "w" if args.force else "x"
    try:
        with open(args.output, outmode) as ofd:
            writer = csv.DictWriter(ofd, fieldnames)
            writer.writeheader()
            writer.writerows(all_results)
            print(f"Wrote {len(all_results)} rows from {len(benchdata)} models to {args.output}")
    except FileExistsError:
        print(f"`{args.output}` exists; use `-f` to overwrite")


if __name__ == "__main__":
    main()

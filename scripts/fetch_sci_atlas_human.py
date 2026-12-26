"""Fetch the 12 human Xenium sections of the SCI-atlas (Burnside et al.) as .h5ad.

Reads each <dataset>-anndata.zarr from the explorer's public object store and
writes <stem>.h5ad (gzip). Writes to .part then os.replace; skips files present,
so an interrupted run can be restarted.

Usage: python fetch_sci_atlas_human.py [out_dir]   (default data/raw/sci_atlas)
"""
import json
import os
import sys
import time
import urllib.request

import anndata
import zarr

COLLECTION = "https://sciatlas.cog.sanger.ac.uk/Burnside_et_al__H_sapiens__Xenium/collection.json"
SUFFIX = "-anndata.zarr"


def main(out_dir: str) -> None:
    os.makedirs(out_dir, exist_ok=True)
    with urllib.request.urlopen(COLLECTION) as r:
        coll = json.load(r)
    root = coll["root"].rstrip("/")
    failed, total = [], 0
    for entry in coll["datasets"]:
        ds = entry["dataset"]
        stem = ds[: -len(SUFFIX)] if ds.endswith(SUFFIX) else ds
        dest = os.path.join(out_dir, f"{stem}.h5ad")
        if os.path.exists(dest):
            print(f"skip {stem} (present)", flush=True)
            continue
        t0 = time.time()
        try:
            for attempt in range(1, 5):  # retry transient network drops
                try:
                    adata = anndata.read_zarr(zarr.open_group(f"{root}/{ds}", mode="r"))
                    break
                except Exception as e:
                    if attempt == 4:
                        raise
                    print(f"retry {stem} (attempt {attempt}): {e!r}", flush=True)
                    time.sleep(15 * attempt)
            part = dest + ".part"
            adata.write_h5ad(part, compression="gzip")
            os.replace(part, dest)
            total += adata.n_obs
            print(f"ok   {stem}: {adata.n_obs} cells x {adata.n_vars} genes "
                  f"({time.time() - t0:.0f}s)", flush=True)
        except Exception as e:  # keep going; report at end
            failed.append(stem)
            print(f"FAIL {stem}: {e!r}", flush=True)
    print(f"done; new cells written {total}; failed: {failed or 'none'}", flush=True)
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "data/raw/sci_atlas")

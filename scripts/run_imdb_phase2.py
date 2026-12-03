"""Execute the IMDb phase 2 cells in a fresh notebook kernel using the frozen encoder."""
import ast
import argparse
import asyncio
import hashlib
import json
import os
import tempfile
from pathlib import Path

import nbformat
from nbclient import NotebookClient
from nbclient.exceptions import CellExecutionError


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify-only", action="store_true",
                        help="Verify the benchmark and published embedding artifacts without a corpus run or K-Means fit.")
    options = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    path = root / "book" / "06_text_preprocessing.ipynb"
    scratch = root / ".tmp"
    scratch.mkdir(exist_ok=True)
    if os.name == "nt":
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
    notebook = nbformat.read(path, as_version=4)
    original = {c.id: c for c in notebook.cells}
    selected = [original[name] for name in ("mini-assets", "mini-token-code", "mini-forward-code")]
    # Reuse the exact function bodies without repeating the 24 timing runs of phase 1.
    needed = {"mini-audit": "mini_state_hash", "mini-bench-method": "mini_run_batches",
              "mini-chunk-cost": "mini_chunk_vectors"}
    defs = ["import numpy as np"]
    for cell_id, name in needed.items():
        source = original[cell_id].source
        node = next(n for n in ast.parse(source).body if isinstance(n, ast.FunctionDef) and n.name == name)
        defs.append(ast.get_source_segment(source, node))
    selected.append(nbformat.v4.new_code_cell("\n\n".join(defs)))
    experiment = nbformat.v4.new_notebook(cells=selected, metadata=notebook.metadata)
    client = NotebookClient(experiment, timeout=14400, kernel_name="python3", record_timing=False)
    frozen = hashlib.sha256(json.dumps(json.loads(path.read_bytes())["cells"][:179],
                                      sort_keys=True, ensure_ascii=False).encode()).hexdigest()
    with client.setup_kernel(cwd=str(path.parent)):
        for i, c in enumerate(selected):
            client.execute_cell(c, i)
        done = set()
        audit_cells = {"p2-host", "p2-setup", "p2-path-tests", "p2-reuse-audit", "p2-chunk-bands"}
        while True:
            current = nbformat.read(path, as_version=4)
            remaining = [c for c in current.cells if c.id.startswith("p2-")
                         and c.cell_type == "code" and c.id not in done
                         and (not options.verify_only or c.id in audit_cells)]
            if not remaining:
                break
            cell = remaining[0]
            print("START", cell.id, flush=True)
            experiment.cells.append(cell)
            slot = len(experiment.cells)-1
            try:
                client.execute_cell(cell, slot)
            except CellExecutionError as exc:
                if cell.id != "p2-host" or exc.ename != "Phase1BenchmarkRequired":
                    raise
                # A fresh machine measures its own grid and produces a local explicit reference.
                print("Preparing the local phase 1 benchmark", flush=True)
                for key in ("mini-pilot-code", "mini-audit", "mini-bench-sample", "mini-bench-method",
                            "mini-bench-times", "mini-bench-integrity", "mini-cache-api", "mini-chunk-cost"):
                    prerequisite = original[key].copy()
                    experiment.cells.append(prerequisite)
                    client.execute_cell(prerequisite, len(experiment.cells)-1)
                client.execute_cell(cell, slot)
            raw = json.loads(path.read_bytes())
            assert hashlib.sha256(json.dumps(raw["cells"][:179], sort_keys=True,
                                            ensure_ascii=False).encode()).hexdigest() == frozen
            destination = next(c for c in raw["cells"] if c["id"] == cell.id)
            assert "".join(destination["source"]) == cell.source
            destination["execution_count"] = cell.execution_count
            destination["outputs"] = json.loads(nbformat.writes(nbformat.v4.new_notebook(cells=[cell])))["cells"][0]["outputs"]
            with tempfile.TemporaryDirectory(dir=scratch) as work:
                stage = Path(work) / "chapter"
                stage.write_text(json.dumps(raw, ensure_ascii=False, indent=1)+"\n", encoding="utf8")
                stage.replace(path)
            done.add(cell.id)
            print("OK", cell.id, flush=True)


if __name__ == "__main__":
    main()

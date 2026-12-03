"""Run each research notebook in a fresh kernel and retain local execution evidence."""
import argparse
import asyncio
import hashlib
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path
from time import monotonic

import nbformat
from nbclient import NotebookClient


ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / "book"
EVIDENCE = BOOK / "_build" / "verification"
MANIFEST = EVIDENCE / "clean_run.json"
CHAPTERS = ("01_EDA_tabular", "02_preprocessing_tabular", "03_EDA_text", "06_text_preprocessing")


def sha(data):
    return hashlib.sha256(data).hexdigest()


def source_digest(nb):
    return sha(json.dumps([c.source for c in nb.cells], ensure_ascii=False).encode())


def save(state):
    stage = MANIFEST.with_suffix(".staging")
    stage.write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf8")
    stage.replace(MANIFEST)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--resume", action="store_true", help="Reuse verified complete chapters from this run.")
    args = parser.parse_args()
    EVIDENCE.mkdir(parents=True, exist_ok=True)
    resume = args.resume and MANIFEST.is_file()
    state = json.loads(MANIFEST.read_bytes()) if resume else {
        "started_utc": datetime.now(timezone.utc).isoformat(), "python": sys.version.split()[0],
        "kernel_per_notebook": True, "chapters": {},
    }
    if resume and state["python"] != sys.version.split()[0]:
        raise RuntimeError("Use the same Python version or start a fresh verification.")
    if state.get("benchmark"):
        os.environ.setdefault("MINILM_BENCHMARK_RUN", state["benchmark"])
    elif os.environ.get("MINILM_BENCHMARK_RUN"):
        state["benchmark"] = os.environ["MINILM_BENCHMARK_RUN"]
    state["status"] = "running"
    state["runner_pid"] = os.getpid()
    state["blas_threads"] = {key: os.environ.get(key) for key in
                             ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS")}
    save(state)
    if os.name == "nt":
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())

    for name in CHAPTERS:
        source = BOOK / (name + ".ipynb")
        evidence = EVIDENCE / source.name
        nb = nbformat.read(source, as_version=4)
        fingerprint = source_digest(nb)
        prior = state["chapters"].get(name, {})
        if (resume and prior.get("status") == "passed" and prior.get("source_sha256") == fingerprint
                and evidence.is_file() and sha(evidence.read_bytes()) == prior["executed_notebook_sha256"]):
            print("Verified previous chapter", name, flush=True)
            continue
        code = [c for c in nb.cells if c.cell_type == "code"]
        for cell in code:
            cell.outputs = []
            cell.execution_count = None
        result = {"source_sha256": fingerprint, "code_cells": len(code), "completed": 0}
        state["chapters"][name] = result
        started = monotonic()
        try:
            client = NotebookClient(nb, timeout=10800, kernel_name="python3", record_timing=False)
            with client.setup_kernel(cwd=str(BOOK)):
                for index, cell in enumerate(nb.cells):
                    if cell.cell_type != "code":
                        continue
                    result["active"] = cell.id
                    save(state)
                    print(name, result["completed"] + 1, "/", len(code), cell.id, flush=True)
                    client.execute_cell(cell, index)
                    if cell.execution_count != result["completed"] + 1 or any(
                        out.output_type == "error" for out in cell.outputs
                    ):
                        raise RuntimeError(f"Unexpected execution state in {name}/{cell.id}")
                    result["completed"] += 1
            nbformat.validate(nb)
            if source_digest(nbformat.read(source, as_version=4)) != fingerprint:
                raise RuntimeError(f"Source changed during execution: {source.name}")
            nbformat.write(nb, evidence)
            result.update(status="passed", elapsed_s=round(monotonic() - started, 1),
                          executed_notebook_sha256=sha(evidence.read_bytes()))
            result.pop("active", None)
            save(state)
            print("PASS", name, result["elapsed_s"], flush=True)
        except BaseException as exc:
            result.update(status="failed", elapsed_s=round(monotonic() - started, 1), error=str(exc)[-2500:])
            state["status"] = "failed"
            save(state)
            raise
    state.update(status="passed", finished_utc=datetime.now(timezone.utc).isoformat())
    save(state)


if __name__ == "__main__":
    main()

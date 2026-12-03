"""Execute the self-contained Linear SVM section and preserve the earlier notebook cells."""
import asyncio
import hashlib
import json
import os
import tempfile
from pathlib import Path

import nbformat
from nbclient import NotebookClient


def main():
    root = Path(__file__).resolve().parents[1]
    path = root / "book" / "06_text_preprocessing.ipynb"
    scratch = root / ".tmp"
    scratch.mkdir(exist_ok=True)
    if os.name == "nt":
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
    original = path.read_bytes()
    raw = json.loads(original)
    notebook = nbformat.reads(original.decode("utf8"), as_version=4)
    selected = [c for c in notebook.cells if c.id.startswith("p3-") and c.cell_type == "code"]
    if not selected:
        raise ValueError("Missing phase 3 cells")
    experiment = nbformat.v4.new_notebook(cells=selected, metadata=notebook.metadata)
    client = NotebookClient(experiment, timeout=7200, kernel_name="python3", record_timing=False)
    with client.setup_kernel(cwd=str(path.parent)):
        for index, cell in enumerate(selected):
            print("START", cell.id, flush=True)
            client.execute_cell(cell, index)
            print("OK", cell.id, flush=True)
    by_id = {c["id"]: c for c in json.loads(nbformat.writes(experiment))["cells"]}
    for cell in raw["cells"]:
        if cell["id"] in by_id:
            result = by_id[cell["id"]]
            cell.update(outputs=result["outputs"], execution_count=result["execution_count"])
    with tempfile.TemporaryDirectory(dir=scratch) as workspace:
        stage = Path(workspace) / path.name
        stage.write_text(json.dumps(raw, ensure_ascii=False, indent=1)+"\n", encoding="utf8")
        if hashlib.sha256(path.read_bytes()).digest() != hashlib.sha256(original).digest():
            raise RuntimeError("Notebook changed during execution")
        stage.replace(path)


if __name__ == "__main__":
    main()

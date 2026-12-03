"""Run the Adult weighting/threshold supplement using the verified section 9 archive."""
import ast
import asyncio
import json
import os
import tempfile
from pathlib import Path

import nbformat
from nbclient import NotebookClient


def main():
    root = Path(__file__).resolve().parents[1]
    path = root / "book" / "02_preprocessing_tabular.ipynb"
    if not (root / "data/processed/adult_resampling.zip").is_file():
        raise FileNotFoundError("Run Adult through §9.5 first to create adult_resampling.zip")
    original = path.read_bytes()
    full = nbformat.reads(original.decode("utf8"), as_version=4)
    cells = {cell.id: cell for cell in full.cells}
    source = cells["step5-category-fit"].source
    helper = next(node for node in ast.parse(source).body
                  if isinstance(node, ast.FunctionDef) and node.name == "category_predictions")
    prerequisites = [cells["step5-data"], nbformat.v4.new_code_cell(ast.get_source_segment(source, helper)),
                     cells["select-design"]]
    section = [c for c in full.cells if c.cell_type == "code" and c.id.startswith("balx-")]
    if not section:
        raise ValueError("Missing Adult supplement cells")
    run = nbformat.v4.new_notebook(cells=prerequisites + section, metadata=full.metadata)
    if os.name == "nt":
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
    client = NotebookClient(run, timeout=1800, kernel_name="python3", record_timing=False)
    with client.setup_kernel(cwd=str(path.parent)):
        for i, cell in enumerate(run.cells):
            print("RUN", cell.id, flush=True)
            client.execute_cell(cell, i)
    results = {c["id"]: c for c in json.loads(nbformat.writes(run))["cells"]}
    raw = json.loads(original)
    for cell in raw["cells"]:
        if cell["cell_type"] == "code" and cell["id"].startswith("balx-"):
            result = results[cell["id"]]
            cell.update(outputs=result["outputs"], execution_count=result["execution_count"])
    scratch = root / ".tmp"
    scratch.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=scratch) as folder:
        stage = Path(folder) / path.name
        stage.write_text(json.dumps(raw, ensure_ascii=False, indent=1) + "\n", encoding="utf8")
        if path.read_bytes() != original:
            raise RuntimeError("Notebook changed during execution")
        stage.replace(path)
    print("Completed", len(section), "supplement cells")


if __name__ == "__main__":
    main()

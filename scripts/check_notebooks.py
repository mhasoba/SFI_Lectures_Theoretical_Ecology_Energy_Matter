"""Execute each notebook in a fresh kernel without overwriting student work."""
from pathlib import Path
import argparse

import nbformat
from nbclient import NotebookClient

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--save-examples", action="store_true", help="overwrite notebooks with executed examples")
args = parser.parse_args()

folder = Path(__file__).resolve().parents[1] / 'compendium' / 'notebooks'
for name in ('01_single_consumer', '02_two_consumers', '03_community'):
    doc = nbformat.read(folder / (name + '.ipynb'), as_version=4)
    nbformat.validate(doc)
    # Start with the same state as a notebook with all outputs cleared.
    for cell in doc.cells:
        if cell.cell_type == 'code':
            cell.outputs = []
            cell.execution_count = None
    NotebookClient(doc, timeout=45, kernel_name='python3').execute(cwd=str(folder))
    print(f'{name} passed', flush=True)
    # Keep static examples readable on GitHub. Widgets need a live kernel.
    if args.save_examples:
        doc.metadata.pop('widgets', None)
        for cell in doc.cells:
            if cell.cell_type == 'code':
                cell.metadata.pop('execution', None)
                if 'interact_manual(' in cell.source:
                    cell.outputs = []
        nbformat.write(doc, folder / (name + '.ipynb'))

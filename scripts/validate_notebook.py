"""Wykonuj wyłącznie kopie; zachowaj oryginał i zapisuj nowe wyniki oddzielnie."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import tempfile

ROOT = Path(__file__).resolve().parents[1]

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--adapt-inputs', action='store_true', help='Adapt filenames and CSV delimiter only')
    args = parser.parse_args()
    import nbformat
    from nbclient import NotebookClient
    original = ROOT / 'notebooks/detekcja_pulsarow_MLP_notebook.ipynb'
    digest = hashlib.sha256(original.read_bytes()).hexdigest()
    notebook = nbformat.read(original, as_version=4)
    nbformat.validate(notebook)
    mode = 'adapted' if args.adapt_inputs else 'original'
    output = ROOT / 'results/runs' / mode
    output.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='pulsar-notebook-') as directory:
        if args.adapt_inputs:
            for cell in notebook.cells:
                if cell.cell_type == 'code':
                    cell.source = cell.source.replace('"train.csv"', repr(str(ROOT / 'data/pulsar_data_train.csv')))
                    cell.source = cell.source.replace('"test.csv"', repr(str(ROOT / 'data/pulsar_data_test.csv')))
                    cell.source = cell.source.replace('sep=";"', 'sep=","')
        client = NotebookClient(notebook, timeout=600, kernel_name='python3', resources={'metadata': {'path': directory}})
        status = {'mode': mode, 'schema_validation': 'passed', 'success': False,
                  'adaptations': ['input filenames', 'CSV delimiter'] if args.adapt_inputs else []}
        try:
            client.execute()
            status['success'] = True
            predictions = Path(directory) / 'predictions_test.csv'
            if predictions.exists():
                (output / predictions.name).write_bytes(predictions.read_bytes())
        except Exception as exc:
            status['error'] = str(exc)
        finally:
            nbformat.write(notebook, output / 'executed.ipynb')
            status['original_unchanged'] = hashlib.sha256(original.read_bytes()).hexdigest() == digest
            (output / 'status.json').write_text(json.dumps(status, indent=2) + '\n')
            print(json.dumps(status, indent=2))
        if not status['success']:
            raise SystemExit(1)

if __name__ == '__main__':
    main()

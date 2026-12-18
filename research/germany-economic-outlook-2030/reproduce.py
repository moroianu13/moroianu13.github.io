from pathlib import Path
import nbformat
from nbclient import NotebookClient
root = Path(__file__).resolve().parent
path = root / 'Germany_Economic_Outlook_2030.ipynb'
nb = nbformat.read(path, as_version=4)
NotebookClient(nb, timeout=120, kernel_name='python3', resources={'metadata': {'path': str(root)}}).execute()
nbformat.write(nb, path)
print('Notebook executed successfully.')

"""Build dashboard/index.html by placing the clean records inside the HTML template."""
from pathlib import Path
import json
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = ROOT / 'dashboard/template.html'

# Dashboard name -> column in the clean data. These become short lists of labels.
LABELS = {'date':'date', 'shift':'shift', 'machine':'machine_id', 'product':'product_type',
    'reason':'downtime_reason', 'defect':'defect_type'}
# The order matches how dashboard/template.html reads each row.
NUMBERS = ['planned_quantity','actual_quantity','good_quantity','scrap_quantity','ideal_cycle_time_sec',
    'planned_production_min','runtime_min','setup_time_min','downtime_min']

def dashboard_data(clean):
    # Store each repeated label once and refer to it by position, to keep the file small.
    frame = clean.copy()
    frame['date'] = pd.to_datetime(frame['date']).dt.strftime('%Y-%m-%d')
    labels = {name: sorted(frame[column].unique().tolist()) for name, column in LABELS.items()}
    labels['shift'].sort(key=['Morning','Afternoon','Night'].index)
    operations = frame.drop_duplicates('machine_id').set_index('machine_id')['operation']
    columns = [frame[column].map(labels[name].index).tolist() for name, column in LABELS.items()]
    columns += [frame[column].tolist() for column in NUMBERS]
    return {'labels':labels, 'operation_of_machine':[operations[m] for m in labels['machine']],
        'rows':[list(row) for row in zip(*columns)]}

def build_dashboard(clean, output):
    # Dashboard ratios are calculated in the browser, so only row-level records are stored here.
    data = json.dumps(dashboard_data(clean), separators=(',',':'), allow_nan=False).replace('<', '\\u003c')
    page = TEMPLATE.read_text(encoding='utf-8').replace('__DATA__', data)
    output = Path(output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(page, encoding='utf-8', newline='\n')

if __name__ == '__main__':
    build_dashboard(pd.read_csv(ROOT / 'data/processed/manufacturing_clean.csv'), ROOT / 'dashboard/index.html')
    print('Open dashboard/index.html in a browser.')

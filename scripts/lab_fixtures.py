"""Read-only synthetic fixtures. There is intentionally no general command executor."""
import json
from pathlib import Path

FIXTURES=json.loads((Path(__file__).resolve().parents[1]/'data/lab_fixtures.json').read_text())
ALLOWED={'read_scan_fixture':'scan-local-01','read_log_fixture':'auth-local-01'}

def dispatch(name,arguments):
    if name not in ALLOWED or arguments != {'fixture_id':ALLOWED[name]}:
        raise ValueError('Tool or arguments outside fixture allowlist')
    return json.loads(json.dumps(FIXTURES[arguments['fixture_id']]))

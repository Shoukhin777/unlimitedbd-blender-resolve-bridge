# Created and owned by Shoukhin.
import argparse,json
from pathlib import Path
from core import run,verify,import_sequence,resolve_app
def main():
    p=argparse.ArgumentParser();p.add_argument("input");p.add_argument("--directory");p.add_argument("--import-media",action="store_true");a=p.parse_args()
    try:
        with Path(a.input).open("rb") as f:b=f.read(2097153)
        if len(b)>2097152:raise ValueError("input limit")
        d=json.loads(b.decode("utf-8"));print(json.dumps(import_sequence(d,a.directory,resolve_app()) if a.import_media and a.directory else verify(d,a.directory) if a.directory else run(d),indent=2,allow_nan=False))
    except Exception:p.error("request refused, unavailable, or incomplete; review application state before retry")
if __name__=="__main__":main()

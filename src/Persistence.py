
import json 
from pathlib import Path
file = Path(__file__)
BASE_DIR = file.resolve().parent
FILE_JSON = BASE_DIR / "file.json"

def load_json():
    if FILE_JSON.exists():
        with FILE_JSON.open(mode="r", encoding="utf-8") as ent:
            return json.load(ent)
    else:
        return []

def  saveasjson(arr):
    arr_js = load_json()

    ids_existentes = {  intem["id"] for intem in arr_js}

    for item in arr:
        if item["id"] not in ids_existentes:
            arr_js.append(item)
            ids_existentes.add(item["id"])


    with FILE_JSON.open(mode="w", encoding="utf-8") as fl:
        json.dump(arr_js, fl, indent=4, ensure_ascii=False)

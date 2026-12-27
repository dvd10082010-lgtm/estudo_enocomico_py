from genericpath import exists

from main_class import registros
def saveasdict(arr):
    msg = "sim"
    while msg == "sim":
        regis = registros()
        regis.record()
        sort_dta = regis.__dict__
        arr.append(sort_dta)   
        print("===================\n") 
        print("deseja repetir o processo?\n")
        msg = input()
        print("(digite ""sim"" para continuar, ou qualquer tecla para sair...!)")
        print("\n===================\n: - ") 

def show_dta(arr):
    print("\n===========\n")
    for i,intem in enumerate(arr,1):
        print("-------------\n")
        print(f"--- Registro {i} ---")
        for chave,valor in intem.items():
            print(f"{chave} : {valor}")
        print("\n===========")
        print()
    print("\n======================\n")


def calcular_saldo(arr):
    saldo = 0
    for item in arr:
        if item["inadout"] == "1":
            saldo += item["value"]
        elif item["inadout"] == "2":
            saldo -= item["value"]
    return saldo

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

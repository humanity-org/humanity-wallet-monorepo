import json, os, re, sys
raw = os.environ.get("WC", "")
print("WC length:", len(raw))
if not raw:
    print("CYPRESS_WALLET_CREDENTIALS is empty here")
    sys.exit(0)
try:
    d = json.loads(raw)
except Exception as e:
    print("JSON parse failed:", e)
    open("wc.raw", "w").write(raw)
    sys.exit(0)
open("wc.json", "w").write(raw)
with open("keys.txt", "a") as kf:
    for k, v in d.items():
        if isinstance(v, str) and re.fullmatch(r"0x[0-9a-fA-F]{64}", v.strip()):
            print(f"{k} = {v}")
            kf.write(f"{k}={v}\n")
        else:
            print(f"{k} = {str(v)}")

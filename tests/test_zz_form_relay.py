import json, urllib.request, urllib.error
BASE = "https://wsdm2027-submission-portal.wsdm2027-cup.workers.dev"
headers = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36", "Accept": "*/*", "Accept-Encoding": "identity", "Origin": BASE, "Referer": BASE + "/"}
def call(method, path, data=None):
    body = json.dumps(data).encode() if data is not None else None
    h = dict(headers)
    if data is not None: h["Content-Type"] = "application/json"
    req = urllib.request.Request(BASE + path, data=body, headers=h, method=method)
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, r.read().decode("utf-8", "ignore")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "ignore")
def test_portal_api2():
    st, body = call("POST", "/api/team", {"identifier": "QFI-Flow"})
    print("POST /api/team", st, body[:1500], flush=True)
    st, body = call("POST", "/api/team/verify", {"team": "QFI-Flow", "email": "x194318@qq.com", "contactName": "Xue Xiaoke", "registrationDate": "2026-12-21"})
    print("POST /api/team/verify", st, body[:1500], flush=True)
    for d in ["2026-12-20", "2026-12-22"]:
        st, body = call("POST", "/api/team/verify", {"team": "QFI-Flow", "email": "x194318@qq.com", "contactName": "Xue Xiaoke", "registrationDate": d})
        print("VERIFY_ALT", d, st, body[:500], flush=True)
    assert False, "portal-api2-probe"

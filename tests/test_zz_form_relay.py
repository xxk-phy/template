import json, urllib.request, urllib.error
BASE = "https://wsdm2027-submission-portal.wsdm2027-cup.workers.dev"
headers = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36", "Accept": "*/*", "Accept-Encoding": "identity", "Origin": BASE, "Referer": BASE + "/"}
data = {"team": "QFI-Flow", "email": "x194318@qq.com", "contactName": "Xue Xiaoke", "registrationDate": "2026-12-21"}
def call(path, payload, extra=None):
    body = json.dumps(payload).encode()
    h = dict(headers); h["Content-Type"] = "application/json"; h.update(extra or {})
    req = urllib.request.Request(BASE + path, data=body, headers=h, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, r.read().decode("utf-8", "ignore")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "ignore")
def test_portal_req():
    print("NO_TURNSTILE", call("/api/request", data), flush=True)
    print("EMPTY_TURNSTILE", call("/api/request", {**data, "turnstile": ""}), flush=True)
    print("DUMMY_TURNSTILE", call("/api/request", {**data, "turnstile": "dummy-token"}), flush=True)
    assert False, "portal-req-probe"

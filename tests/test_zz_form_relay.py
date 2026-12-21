import json, urllib.request, urllib.error, re
BASE = "https://wsdm2027-submission-portal.wsdm2027-cup.workers.dev"
headers = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36", "Accept": "*/*", "Accept-Encoding": "identity"}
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
def test_portal_api():
    for path in ["/api/config", "/api/team?identifier=QFI-Flow"]:
        st, body = call("GET", path)
        print("GET", path, st, body[:1500], flush=True)
    st, body = call("POST", "/api/team", {"identifier": "QFI-Flow"})
    print("POST /api/team", st, body[:1500], flush=True)
    st, body = call("POST", "/api/team/verify", {"team": "QFI-Flow", "email": "x194318@qq.com", "contactName": "Xue Xiaoke", "registrationDate": "2026-12-21"})
    print("POST /api/team/verify", st, body[:1500], flush=True)
    st, body = call("GET", "/submission")
    print("GET /submission", st, len(body), flush=True)
    print("SUBMISSION_SCRIPTS", re.findall(r'<script[^>]*src="([^"]+)"', body), flush=True)
    print("SUBMISSION_FORMS", re.findall(r'<form[^>]*>', body), flush=True)
    print("SUBMISSION_BODY", body[:5000].replace("\n", " "), flush=True)
    assert False, "portal-api-probe"

import urllib.request
BASE = "https://wsdm2027-submission-portal.wsdm2027-cup.workers.dev"
def test_portal_js():
    headers = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36", "Accept": "*/*", "Accept-Encoding": "identity"}
    req = urllib.request.Request(BASE + "/app.js", headers=headers)
    with urllib.request.urlopen(req, timeout=60) as r:
        status = r.status; body = r.read().decode("utf-8", "ignore")
    print("JS_STATUS", status, "LEN", len(body), flush=True)
    print("JS_BEGIN", flush=True)
    for i in range(0, len(body), 3000):
        print("JSCHUNK%03d " % (i//3000) + body[i:i+3000].replace("\n", "\\n"), flush=True)
    print("JS_END", flush=True)
    assert False, "portal-js-probe"

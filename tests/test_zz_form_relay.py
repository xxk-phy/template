import re, urllib.request
PORTAL = "https://wsdm2027-submission-portal.wsdm2027-cup.workers.dev/"
def test_portal_probe():
    headers = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36", "Accept": "text/html,application/xhtml+xml,*/*;q=0.8", "Accept-Encoding": "identity"}
    req = urllib.request.Request(PORTAL, headers=headers)
    with urllib.request.urlopen(req, timeout=60) as r:
        status = r.status; final = r.geturl(); body = r.read().decode("utf-8", "ignore")
    print("PORTAL_STATUS", status, "FINAL", final, "LEN", len(body), flush=True)
    print("PORTAL_SCRIPTS", re.findall(r'<script[^>]*src="([^"]+)"', body), flush=True)
    print("PORTAL_LINKS", re.findall(r'<link[^>]*href="([^"]+)"', body)[:20], flush=True)
    print("PORTAL_BODY_HEAD", body[:6000].replace("\n", " "), flush=True)
    print("PORTAL_BODY_TAIL", body[-6000:].replace("\n", " "), flush=True)
    assert False, "portal-probe"

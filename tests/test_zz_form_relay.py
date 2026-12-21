import re, urllib.request

URL = "https://docs.google.com/forms/d/e/1FAIpQLSddTIzBP3PdGSzp6jAiMErPn8EvGdzsxvKf4Ra8H5TgE26DmA/viewform?hl=en"

def test_fetch_form():
    req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36", "Accept-Encoding": "identity"})
    with urllib.request.urlopen(req, timeout=90) as r:
        html = r.read().decode("utf-8", "ignore")
    print("HTTP_LEN", len(html))
    forms = re.findall(r"<form[^>]*>", html, re.I)
    print("FORMS", forms[:5])
    inputs = re.findall(r"<input[^>]*>", html, re.I)
    print("INPUT_COUNT", len(inputs))
    for x in inputs[:40]:
        print("INPUT", x[:500])
    names = re.findall(r'name="([^"]+)"', html)
    print("NAMES", sorted(set(names)))
    low = html.lower()
    for kw in ["emailaddress", "collect_email", "email", "required", "sign in", "accounts.google.com", "fb_dtsg", "freebird"]:
        idxs = [m.start() for m in re.finditer(re.escape(kw), low)][:3]
        print("KW", kw, "count", low.count(kw), "idxs", idxs)
        for i in idxs[:2]:
            print("CTX", kw, repr(html[max(0,i-150):i+250]))
    print("SNIPPET_END", html[-3000:])
    assert False, "relay-output-2"

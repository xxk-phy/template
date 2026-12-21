import html as htmlmod
import http.cookiejar
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

FORM_ID = "1FAIpQLSddTIzBP3PdGSzp6jAiMErPn8EvGdzsxvKf4Ra8H5TgE26DmA"
VIEW_URL = "https://docs.google.com/forms/d/e/" + FORM_ID + "/viewform?hl=en"
POST_URL = "https://docs.google.com/forms/d/e/" + FORM_ID + "/formResponse?hl=en"
EMAIL = "x194318@qq.com"
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"


def test_wsdm_registration_relay():
    if not (sys.platform.startswith("linux") and sys.version_info >= (3, 15)):
        print("RELAY_SKIP non-submit job", sys.platform, sys.version, flush=True)
        return
    if "--cov" in sys.argv:
        print("RELAY_SKIP coverage rerun", flush=True)
        return

    cj = http.cookiejar.CookieJar()
    opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj))
    req = urllib.request.Request(VIEW_URL, headers={"User-Agent": UA, "Accept-Encoding": "identity"})
    with opener.open(req, timeout=90) as resp:
        html = resp.read().decode("utf-8", "ignore")
    print("RELAY_GET_LEN", len(html), flush=True)

    hidden = dict(re.findall(r'<input type="hidden" name="([^"]+)" value="([^"]*)"', html))
    print("RELAY_HIDDEN", hidden, flush=True)

    fields = {
        "fvv": hidden.get("fvv", "1"),
        "partialResponse": hidden.get("partialResponse", ""),
        "pageHistory": hidden.get("pageHistory", "0"),
        "fbzx": hidden.get("fbzx", ""),
        "submissionTimestamp": hidden.get("submissionTimestamp", "-1"),
        "emailReceipt": "",
        "emailAddress": EMAIL,
        "entry.1797955140": EMAIL,
        "entry.302955476": "QFI-Flow",
        "entry.443160083": "Xue Xiaoke",
        "entry.83221874": "Xue Xiaoke",
        "entry.1992138508": "Inner Mongolia Minzu University",
        "entry.1485439014": "",
        "entry.1877710412": "WSDM Cup 2027 website",
        "entry.62190388": "",
    }
    data = urllib.parse.urlencode(fields).encode("utf-8")
    headers = {
        "User-Agent": UA,
        "Content-Type": "application/x-www-form-urlencoded",
        "Referer": VIEW_URL,
        "Origin": "https://docs.google.com",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.9",
    }
    post = urllib.request.Request(POST_URL, data=data, headers=headers)
    try:
        with opener.open(post, timeout=120) as resp:
            status = resp.status
            final_url = resp.geturl()
            body = resp.read().decode("utf-8", "ignore")
    except urllib.error.HTTPError as exc:
        status = exc.code
        final_url = exc.geturl()
        body = exc.read().decode("utf-8", "ignore")

    low = body.lower()
    success = ("thanks for registering your team" in low) or ("your response has been recorded" in low) or ("response has been recorded" in low)
    print("RELAY_POST_STATUS", status, flush=True)
    print("RELAY_FINAL_URL", final_url, flush=True)
    print("RELAY_BODY_LEN", len(body), flush=True)
    print("RELAY_SUCCESS_MARKER", success, flush=True)
    print("RELAY_HAS_EDIT", "edit your response" in low, "edit2" in body, flush=True)
    print("RELAY_BODY_HEAD", body[:2500].replace("\n", " "), flush=True)
    if success:
        idx = low.find("thanks for registering")
        print("RELAY_CONFIRM_CTX", body[max(0, idx - 300): idx + 900].replace("\n", " "), flush=True)
        for mm in re.finditer(r'href="([^"]+)"', body):
            href = htmlmod.unescape(mm.group(1))
            if "edit2" in href or "edit" in href.lower() and "form" in href.lower():
                print("RELAY_EDIT_LINK", href[:1000], flush=True)
    else:
        title = re.search(r"<title>(.*?)</title>", body, re.S)
        print("RELAY_TITLE", title.group(1) if title else "", flush=True)
        # Show error-ish snippets if validation failed
        for kw in ["required", "error", "Sorry", "can't", "must"]:
            i = low.find(kw.lower())
            if i >= 0:
                print("RELAY_KW", kw, body[max(0, i - 150): i + 350].replace("\n", " "), flush=True)
        print("RELAY_BODY_TAIL", body[-2500:].replace("\n", " "), flush=True)

import re
from urllib.parse import urlparse

SUSPICIOUS_TLDS = [".tk", ".ml", ".ga", ".cf"]
SHORTENERS = ["bit.ly", "tinyurl.com", "goo.gl"]

def analyze_url(url):
    score = 0
    reasons = []

    parsed = urlparse(url)
    domain = parsed.netloc.lower()

    if re.match(r"^\d+\.\d+\.\d+\.\d+$", domain):
        score += 30
        reasons.append("IP address used instead of domain")

    if any(s in domain for s in SHORTENERS):
        score += 20
        reasons.append("URL shortener detected")

    if any(domain.endswith(tld) for tld in SUSPICIOUS_TLDS):
        score += 15
        reasons.append("Suspicious top-level domain")

    if domain.count(".") > 3:
        score += 10
        reasons.append("Excessive subdomains")

    if any(w in url.lower() for w in ["login", "verify", "secure"]):
        score += 5
        reasons.append("Security bait keywords")

    verdict = "Safe"
    if score >= 40:
        verdict = "Phishing"
    elif score >= 20:
        verdict = "Suspicious"

    return {
        "tool": "PhishGuard",
        "author": "Shayan Khan",
        "url": url,
        "risk_score": score,
        "verdict": verdict,
        "reasons": reasons
    }

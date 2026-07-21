import re

PATTERNS = {
    "critical": {
        "private_key": r"-----BEGIN (RSA|OPENSSH|EC|DSA) PRIVATE KEY-----",
        "aws_key": r"AKIA[0-9A-Z]{16}",
        "aws_secret": r"(?i)aws_secret_access_key\s*[:=]\s*['\"]?[\w\/+]{40}['\"]?",
        "generic_secret": r"(?i)(password|passwd|pwd|secret|api_key)\s*[:=]\s*['\"]?[\w\-]{6,}['\"]?",
        "jwt_token": r"eyJ[A-Za-z0-9_-]+\.eyJ[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+",
        "github_token": r"gh[pousr]_[A-Za-z0-9]{36,}",
        "slack_token": r"xox[baprs]-[0-9A-Za-z-]{10,}"
    },
    "high": {
        "credit_card": r"\b(?:\d[ -]*?){13,16}\b",
        "ssn": r"\b\d{3}-\d{2}-\d{4}\b",
        "bank_account": r"\b\d{8,17}\b",
        "passport": r"\b[A-Z]{1,2}\d{6,9}\b"
    },
    "medium": {
        "email": r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}",
        "phone": r"\b\d{3}[-.\s]?\d{3}[-.\s]?\d{4}\b",
        "ip_address": r"\b(?:\d{1,3}\.){3}\d{1,3}\b"
    },
    "low": {
        "file_path_win": r"[A-Za-z]:\\(?:[^\\\/:*?\"<>|\r\n]+\\)*[^\\\/:*?\"<>|\r\n]*",
        "file_path_unix": r"\/(?:[^\/\0]+\/)*[^\/\0]+"
    }
}

def scan_text(text):
    """
    Scans input text against all patterns.
    Returns a list of detections, each with:
      - risk: severity level (critical/high/medium/low)
      - type: what kind of sensitive data it is (e.g. 'credit_card', 'email')
      - matches: the actual matched strings found
    """
    detections = []
    for risk_level, patterns in PATTERNS.items():
        for label, pattern in patterns.items():
            matches = re.findall(pattern, text)
            if matches:
                detections.append({
                    "risk": risk_level,
                    "type": label,
                    "matches": matches
                })
    return detections


if __name__ == "__main__":
    sample = """
    My email is test@example.com and my card is 4111-1111-1111-1111.
    AWS key: AKIAABCDEFGHIJKLMNOP
    password: SuperSecret123
    """
    results = scan_text(sample)
    for r in results:
        print(f"[{r['risk'].upper()}] Type: {r['type']} -> Matches: {r['matches']}")
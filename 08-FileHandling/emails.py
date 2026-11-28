import re
def email_sender(raw_email: str) -> str | None:
    m = re.search(r'^From:\s*.*?<([^>]+)>', raw_email, re.MULTILINE)
    return m.group(1).strip() if m else None
def email_recipient(raw_email: str) -> str | None:
    m = re.search(r'^To:\s*.*?<([^>]+)>', raw_email, re.MULTILINE)
    return m.group(1).strip() if m else None
def email_subject(raw_email: str) -> str | None:
    m = re.search(r'^Subject:\s*(.+)$', raw_email, re.MULTILINE)
    return m.group(1).strip() if m else None
def email_body(raw_email: str) -> str:
    parts = re.split(r'\r?\n\r?\n', raw_email, maxsplit=1)
    return parts[1].strip() if len(parts) > 1 else ''

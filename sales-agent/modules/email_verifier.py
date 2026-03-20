"""
Email Verifier Module — Ryan Serhant Sales Agent
================================================
Zero-cost email verification before any outreach is sent.
Protects sender reputation and domain deliverability.

Verification layers:
1. Syntax check (regex)
2. Disposable email detection (known throwaway domains)
3. DNS MX record lookup (domain can receive email?)
4. SMTP handshake verification (mailbox exists?)

Scoring: each email gets a verification_status:
  - "valid"       → passed all checks, safe to send
  - "risky"       → passed syntax+MX but SMTP inconclusive (catch-all or greylisted)
  - "invalid"     → failed one or more hard checks, DO NOT SEND
  - "disposable"  → throwaway email domain, skip
"""

import re
import dns.resolver
import smtplib
import socket
import logging
import json
import os
from datetime import datetime

logger = logging.getLogger("email_verifier")

# ─── Known disposable/throwaway email domains ────────────────────────────
DISPOSABLE_DOMAINS = {
    "mailinator.com", "guerrillamail.com", "tempmail.com", "throwaway.email",
    "10minutemail.com", "trashmail.com", "yopmail.com", "sharklasers.com",
    "guerrillamailblock.com", "grr.la", "dispostable.com", "maildrop.cc",
    "mailnesia.com", "tempail.com", "tempr.email", "discard.email",
    "discardmail.com", "mailcatch.com", "fakeinbox.com", "trash-mail.com",
    "burnermail.io", "temp-mail.org", "mohmal.com", "getnada.com",
    "emailondeck.com", "crazymailing.com", "tmail.ws", "tmpmail.net",
    "tmpmail.org", "bupmail.com", "nada.email", "deadfake.com",
    "mailsac.com", "inboxbear.com", "spam4.me", "trashmail.me",
}

# ─── Known catch-all / free email providers ──────────────────────────────
FREE_EMAIL_PROVIDERS = {
    "gmail.com", "yahoo.com", "hotmail.com", "outlook.com", "aol.com",
    "icloud.com", "mail.com", "protonmail.com", "zoho.com", "yandex.com",
    "gmx.com", "live.com", "msn.com", "fastmail.com",
}

# ─── Syntax validation ──────────────────────────────────────────────────
EMAIL_REGEX = re.compile(
    r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
)

# ─── Junk/placeholder email patterns ────────────────────────────────────
# These pass syntax/MX checks but are obviously not real contacts
JUNK_EMAIL_USERNAMES = {
    "user", "test", "example", "admin", "webmaster", "postmaster",
    "noreply", "no-reply", "nobody", "null", "void", "fake",
    "placeholder", "filler", "sample", "demo", "default", "root",
    "abuse", "mailer-daemon", "daemon",
    # Common placeholder full-email usernames
    "johndoe", "janedoe", "john.doe", "jane.doe", "jdoe", "testuser",
    "firstname.lastname", "first.last", "yourname", "name", "email",
    # Multilingual placeholder usernames
    "exemple", "beispiel", "ejemplo", "esempio", "voorbeeld",  # example in FR/DE/ES/IT/NL
    "utilisateur", "benutzer", "usuario", "utente", "gebruiker",  # user in FR/DE/ES/IT/NL
    "teste", "prueba", "prova", "prüfung",  # test in PT/ES/IT/DE
    "kontakt", "kontakta", "contato", "contacto",  # contact in DE/SE/PT/ES
    "muster", "modele", "modelo",  # sample in DE/FR/ES
    "correo", "correio", "posta", "courrier",  # mail in ES/PT/IT/FR
    # Generic placeholder names
    "your.name", "yourname", "your.email", "youremail",
    "firstname.lastname", "first.last", "name.surname",
    "your.company", "yourcompany",
    # German/multilingual "your" placeholders
    "deine", "dein", "ihre", "votre", "tu", "tuo", "jouw",
    # Self-referencing placeholders
    "email", "mail", "e-mail",
    # Obvious gibberish
    "xxx", "zzz", "aaa", "bbb", "ccc", "asdf", "qwerty",
}

JUNK_EMAIL_PATTERNS = [
    r"^user@domain\.",          # user@domain.com
    r"^test@test\.",            # test@test.com
    r"@example\.(com|org|net)", # RFC 2606 reserved
    r"\.(webp|png|jpg|jpeg|gif|svg|css|js|html|pdf)$",  # file extensions as TLD
    r"^(info|contact|hello|support)@(godaddy|squarespace|wix|weebly)\.", # hosting defaults
    r"^filler@",                # filler@anything
    r"@sentry\.",               # error tracking
    r"entrepeneur|entrepreneur.*@.*\.(webp|png)", # scraped image filenames
    # Multilingual placeholder patterns
    r"^exemple@domaine\.",      # French: exemple@domaine.fr
    r"^beispiel@(mail|muster|domain)\.", # German: beispiel@mail.ch
    r"^ejemplo@(dominio|correo)\.",  # Spanish: ejemplo@dominio.es
    r"^esempio@(dominio|posta)\.",   # Italian: esempio@dominio.it
    r"^voorbeeld@",             # Dutch: voorbeeld@anything
    r"^(utilisateur|benutzer|usuario|utente)@",  # multilingual "user@"
    r"^(teste|prueba|prova)@",  # multilingual "test@"
    r"@(domaine|beispiel|dominio|esempio|voorbeeld)\.",  # placeholder domains
    r"@yourcompany\.",              # your.name@yourcompany.com
    r"@(yourdomain|yoursite|yourbusiness|yourmail)\.",  # generic placeholder domains
    r"@2x\.",                       # image scale suffix parsed as domain (e.g. name@2x.webp)
    r"[-_]@",                       # trailing dash/underscore before @ (malformed scrape)
    r"^(your|my|the)\.",            # your.name@, my.email@, the.boss@
    r"^(deine|dein|ihre|votre|tuo|jouw)@",  # multilingual "your@" placeholders
    r"^(.)\1{2,}@",                # repeated chars like xxx@, aaa@, zzz@
    r"@(.)\1{2,}\.",               # repeated char domains like @xxx.xxx
]

import re as _re
_JUNK_COMPILED = [_re.compile(p, _re.IGNORECASE) for p in JUNK_EMAIL_PATTERNS]

def is_junk_email(email: str) -> bool:
    """Returns True if email matches known junk/placeholder patterns."""
    email_lower = email.strip().lower()
    local_part = email_lower.split("@")[0] if "@" in email_lower else ""
    
    # Check username blacklist
    if local_part in JUNK_EMAIL_USERNAMES:
        return True
    
    # Check regex patterns
    for pattern in _JUNK_COMPILED:
        if pattern.search(email_lower):
            return True
    
    return False

def check_syntax(email: str) -> bool:
    """Basic syntax validation."""
    if not email or len(email) > 254:
        return False
    return bool(EMAIL_REGEX.match(email.strip().lower()))


def check_disposable(domain: str) -> bool:
    """Returns True if domain is a known disposable/throwaway."""
    return domain.lower() in DISPOSABLE_DOMAINS


def is_free_provider(domain: str) -> bool:
    """Returns True if domain is a free email provider (Gmail, Yahoo, etc.)."""
    return domain.lower() in FREE_EMAIL_PROVIDERS


def check_mx_records(domain: str) -> dict:
    """
    Look up MX records for the domain.
    Returns: {"has_mx": bool, "mx_records": list, "error": str|None}
    """
    try:
        answers = dns.resolver.resolve(domain, "MX")
        mx_records = sorted(
            [(r.preference, str(r.exchange).rstrip(".")) for r in answers],
            key=lambda x: x[0]
        )
        return {
            "has_mx": True,
            "mx_records": mx_records,
            "error": None,
        }
    except dns.resolver.NoAnswer:
        return {"has_mx": False, "mx_records": [], "error": "No MX records found"}
    except dns.resolver.NXDOMAIN:
        return {"has_mx": False, "mx_records": [], "error": "Domain does not exist"}
    except dns.resolver.NoNameservers:
        return {"has_mx": False, "mx_records": [], "error": "No nameservers for domain"}
    except dns.exception.Timeout:
        return {"has_mx": False, "mx_records": [], "error": "DNS timeout"}
    except Exception as e:
        return {"has_mx": False, "mx_records": [], "error": str(e)}


def _check_smtp_inner(email: str, mx_host: str, timeout: int = 5) -> dict:
    """
    Inner SMTP check — performs the actual handshake.
    Called by check_smtp() which wraps it with a hard thread-based timeout.
    """
    result = {"smtp_valid": None, "is_catch_all": False, "error": None}
    
    old_timeout = socket.getdefaulttimeout()
    socket.setdefaulttimeout(timeout)
    try:
        smtp = smtplib.SMTP(timeout=timeout)
        smtp.connect(mx_host, 25)
        smtp.helo("verify.smmarketing.xyz")
        
        # Check if server is catch-all by testing a random address
        random_addr = f"definitely-not-real-xyzzy-99999@{email.split('@')[1]}"
        code_random, _ = smtp.rcpt(random_addr)
        
        if code_random == 250:
            # Server accepts everything — catch-all domain
            result["is_catch_all"] = True
            result["smtp_valid"] = None  # Can't confirm individual mailbox
            logger.info(f"  Catch-all detected for {email.split('@')[1]}")
        
        # Now check the actual email
        code, msg = smtp.rcpt(email)
        
        if code == 250:
            result["smtp_valid"] = True
        elif code in (550, 551, 552, 553, 554):
            result["smtp_valid"] = False
            result["error"] = f"SMTP rejected: {code} {msg.decode('utf-8', errors='ignore')}"
        elif code == 450:
            # Greylisting — inconclusive
            result["smtp_valid"] = None
            result["error"] = "Greylisted (temporary rejection)"
        else:
            result["smtp_valid"] = None
            result["error"] = f"Unknown SMTP response: {code}"
        
        smtp.quit()
        
    except smtplib.SMTPServerDisconnected:
        result["error"] = "SMTP server disconnected"
    except smtplib.SMTPConnectError:
        result["error"] = "Could not connect to SMTP server"
    except socket.timeout:
        result["error"] = "SMTP connection timeout"
    except ConnectionRefusedError:
        result["error"] = "SMTP connection refused"
    except OSError as e:
        result["error"] = f"SMTP OS error: {str(e)}"
    except Exception as e:
        result["error"] = f"SMTP error: {str(e)}"
    finally:
        socket.setdefaulttimeout(old_timeout)
    
    return result


class _SmtpTimeoutError(Exception):
    pass


def _smtp_alarm_handler(signum, frame):
    raise _SmtpTimeoutError("SMTP hard timeout via SIGALRM")


def check_smtp(email: str, mx_host: str, timeout: int = 5) -> dict:
    """
    Perform SMTP handshake to verify if the mailbox exists.
    Does NOT send any email — just checks RCPT TO response.
    Uses SIGALRM for a hard timeout to prevent tar-pit hangs.
    
    Returns: {"smtp_valid": bool|None, "is_catch_all": bool, "error": str|None}
    """
    import signal
    hard_timeout = timeout + 5  # seconds
    
    old_handler = signal.signal(signal.SIGALRM, _smtp_alarm_handler)
    signal.alarm(hard_timeout)
    try:
        result = _check_smtp_inner(email, mx_host, timeout)
        signal.alarm(0)  # Cancel alarm on success
        return result
    except _SmtpTimeoutError:
        return {"smtp_valid": None, "is_catch_all": False, "error": "Hard timeout — SMTP server tar-pitting"}
    finally:
        signal.alarm(0)
        signal.signal(signal.SIGALRM, old_handler)


def verify_email(email: str, skip_smtp: bool = False) -> dict:
    """
    Full email verification pipeline.
    
    Returns dict with:
      - email: the cleaned email
      - status: "valid" | "risky" | "invalid" | "disposable"
      - score: 0-100 confidence score
      - checks: detailed results from each check
      - reason: human-readable explanation
    """
    import urllib.parse
    email = urllib.parse.unquote(email).strip().lower()
    domain = email.split("@")[-1] if "@" in email else ""
    
    result = {
        "email": email,
        "domain": domain,
        "status": "invalid",
        "score": 0,
        "is_free_provider": False,
        "checks": {},
        "reason": "",
        "verified_at": datetime.now().isoformat(),
    }
    
    # 1. Syntax check
    if not check_syntax(email):
        result["reason"] = "Invalid email syntax"
        result["checks"]["syntax"] = False
        logger.info(f"  ❌ {email} — bad syntax")
        return result
    result["checks"]["syntax"] = True
    result["score"] += 20
    
    # 1b. Junk/placeholder check
    if is_junk_email(email):
        result["reason"] = f"Junk/placeholder email detected: {email}"
        result["checks"]["junk"] = True
        logger.info(f"  🗑️ {email} — junk/placeholder email")
        return result
    result["checks"]["junk"] = False
    
    # 2. Disposable check
    if check_disposable(domain):
        result["status"] = "disposable"
        result["reason"] = f"Disposable email domain: {domain}"
        result["checks"]["disposable"] = True
        logger.info(f"  🗑️ {email} — disposable domain")
        return result
    result["checks"]["disposable"] = False
    result["score"] += 10
    
    # 3. Free provider check (not disqualifying, just flagging)
    result["is_free_provider"] = is_free_provider(domain)
    if result["is_free_provider"]:
        result["score"] -= 5  # Slight penalty — business emails preferred
    
    # 4. MX record check
    mx_result = check_mx_records(domain)
    result["checks"]["mx"] = mx_result
    
    if not mx_result["has_mx"]:
        result["reason"] = f"No MX records: {mx_result['error']}"
        result["score"] = max(result["score"], 10)
        logger.info(f"  ❌ {email} — no MX records ({mx_result['error']})")
        return result
    result["score"] += 30
    
    # 5. SMTP verification (optional, can be slow)
    if not skip_smtp and mx_result["mx_records"]:
        mx_host = mx_result["mx_records"][0][1]  # Highest priority MX
        smtp_result = check_smtp(email, mx_host)
        result["checks"]["smtp"] = smtp_result
        
        if smtp_result["smtp_valid"] is True:
            result["status"] = "valid"
            result["score"] += 40
            result["reason"] = "All checks passed — valid mailbox confirmed"
            logger.info(f"  ✅ {email} — VALID (score: {result['score']})")
            
        elif smtp_result["smtp_valid"] is False:
            result["status"] = "invalid"
            result["reason"] = f"Mailbox rejected: {smtp_result['error']}"
            result["score"] = max(result["score"], 20)
            logger.info(f"  ❌ {email} — INVALID ({smtp_result['error']})")
            
        else:
            # Inconclusive — catch-all or greylisted
            if smtp_result["is_catch_all"]:
                result["status"] = "risky"
                result["score"] += 15
                result["reason"] = "Catch-all domain — mailbox may or may not exist"
            else:
                result["status"] = "risky"
                result["score"] += 10
                result["reason"] = f"SMTP inconclusive: {smtp_result.get('error', 'unknown')}"
            logger.info(f"  ⚠️ {email} — RISKY (score: {result['score']})")
    else:
        # Skip SMTP — mark as risky with MX-only confidence
        result["status"] = "risky"
        result["score"] += 10
        result["reason"] = "MX records valid, SMTP check skipped"
        logger.info(f"  ⚠️ {email} — RISKY/MX-only (score: {result['score']})")
    
    return result


def verify_leads(leads: list, skip_smtp: bool = False) -> dict:
    """
    Verify a list of leads. Each lead should have an 'email' field.
    
    Returns: {
        "total": int,
        "valid": int,
        "risky": int,
        "invalid": int,
        "disposable": int,
        "no_email": int,
        "results": [verification results],
        "safe_to_send": [leads with valid/risky emails],
        "do_not_send": [leads with invalid/disposable/no emails],
    }
    """
    stats = {
        "total": len(leads),
        "valid": 0,
        "risky": 0,
        "invalid": 0,
        "disposable": 0,
        "no_email": 0,
        "results": [],
        "safe_to_send": [],
        "do_not_send": [],
    }
    
    logger.info(f"\n{'='*60}")
    logger.info(f"📧 VERIFYING {len(leads)} EMAILS")
    logger.info(f"{'='*60}\n")
    
    for lead in leads:
        email = lead.get("email", "").strip()
        
        if not email:
            stats["no_email"] += 1
            stats["do_not_send"].append(lead)
            continue
        
        result = verify_email(email, skip_smtp=skip_smtp)
        stats["results"].append(result)
        
        # Attach verification data to lead
        lead["email_verification"] = result
        
        if result["status"] == "valid":
            stats["valid"] += 1
            stats["safe_to_send"].append(lead)
        elif result["status"] == "risky":
            stats["risky"] += 1
            # Only send to risky if score >= 50
            if result["score"] >= 50:
                stats["safe_to_send"].append(lead)
            else:
                stats["do_not_send"].append(lead)
        elif result["status"] == "disposable":
            stats["disposable"] += 1
            stats["do_not_send"].append(lead)
        else:
            stats["invalid"] += 1
            stats["do_not_send"].append(lead)
    
    logger.info(f"\n{'='*60}")
    logger.info(f"📊 VERIFICATION RESULTS")
    logger.info(f"  ✅ Valid:      {stats['valid']}")
    logger.info(f"  ⚠️ Risky:      {stats['risky']}")
    logger.info(f"  ❌ Invalid:    {stats['invalid']}")
    logger.info(f"  🗑️ Disposable: {stats['disposable']}")
    logger.info(f"  📭 No email:   {stats['no_email']}")
    logger.info(f"  📬 Safe to send: {len(stats['safe_to_send'])}")
    logger.info(f"{'='*60}\n")
    
    return stats


def save_verification_report(stats: dict, filepath: str = "data/verification_report.json"):
    """Save verification results to file."""
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    report = {
        "verified_at": datetime.now().isoformat(),
        "total": stats["total"],
        "valid": stats["valid"],
        "risky": stats["risky"],
        "invalid": stats["invalid"],
        "disposable": stats["disposable"],
        "no_email": stats["no_email"],
        "safe_count": len(stats["safe_to_send"]),
        "blocked_count": len(stats["do_not_send"]),
        "details": stats["results"],
    }
    with open(filepath, "w") as f:
        json.dump(report, f, indent=2)
    logger.info(f"📄 Verification report saved to {filepath}")


# ─── CLI test ─────────────────────────────────────────────────────────────
if __name__ == "__main__":
    import sys
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    
    if len(sys.argv) > 1:
        test_emails = sys.argv[1:]
    else:
        test_emails = [
            "test@gmail.com",
            "fake@mailinator.com",
            "ceo@microsoft.com",
            "nonexistent@thisisnotarealdomainxyz123.com",
        ]
    
    print(f"\n🔍 Testing {len(test_emails)} emails...\n")
    for email in test_emails:
        result = verify_email(email, skip_smtp=False)
        print(f"  {email}")
        print(f"    Status: {result['status']} | Score: {result['score']}")
        print(f"    Reason: {result['reason']}")
        print()

#!/usr/bin/env python3
"""
Mr. Momo Contact Search Script
Busca datos de contacto y personas de referencia de Mr. Momo

This script searches for contact information and reference persons
of Mr. Momo using various online sources and theHarvester tool.
"""

import argparse
import sys
import json
import subprocess
import re
from datetime import datetime


def search_with_harvester(email=None, domain=None):
    """Search using theHarvester for contact information."""
    print("[*] Searching with theHarvester...")
    try:
        if email:
            result = subprocess.run(
                ["theharvester", "-d", domain or "mr-momo.com", "-l", "50", "-f", "email", "-e", email],
                capture_output=True, text=True, timeout=60
            )
        else:
            result = subprocess.run(
                ["theharvester", "-d", domain or "mr-momo.com", "-l", "50"],
                capture_output=True, text=True, timeout=60
            )
        return result.stdout
    except Exception as e:
        print(f"[!] Error running theHarvester: {e}")
        return ""


def search_web(query):
    """Search the web for contact information."""
    print(f"[*] Web search for: {query}")
    try:
        # Using duckduckgo or similar via command line
        result = subprocess.run(
            ["python3", "-c", f"""
import requests
import sys
try:
    r = requests.get('https://api.duckduckgo.com/', params={{
        'q': '{query}',
        'format': 'json',
        'no_redirect': 1
    }})
    data = r.json()
    for related in data.get('RelatedTopics', []):
        if 'FirstURL' in related:
            print(related['FirstURL'])
except Exception as e:
    print(f'Error: {e}')
            """],
            capture_output=True, text=True, timeout=30
        )
        return result.stdout
    except Exception as e:
        print(f"[!] Error in web search: {e}")
        return ""


def extract_contacts(text):
    """Extract email addresses and phone numbers from text."""
    emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', text)
    phones = re.findall(r'(?:\+?34|0034|34)?[6y9][0-9]{8}', text)
    return emails, phones


def search_mr_momo(reference=None, email=None, domain="mr-momo.com"):
    """Main search function for Mr. Momo contact data."""
    print("\n" + "="*60)
    print("   Mr. Momo Contact Search Tool")
    print("="*60)
    print(f"[*] Domain: {domain}")
    print(f"[*] Reference: {reference or 'N/A'}")
    print(f"[*] Email: {email or 'N/A'}")
    print("-" * 60)

    # Search with theHarvester
    harvester_data = search_with_harvester(email, domain)
    if harvester_data:
        print("[+] theHarvester results:")
        print(harvester_data[:2000])

    # Extract contacts from harvester data
    emails, phones = extract_contacts(harvester_data)

    # Web search
    web_results = search_web(f"Mr. Momo contacto referencia {reference or ''}")
    if web_results:
        print("[+] Web search results:")
        print(web_results[:1000])

    # Summary
    print("-" * 60)
    print("[*] Summary:")
    if emails:
        print(f"[+] Email addresses found: {', '.join(set(emails))}")
    else:
        print("[!] No email addresses found")

    if phones:
        print(f"[+] Phone numbers found: {', '.join(set(phones))}")
    else:
        print("[!] No phone numbers found")

    # Save results
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"mr_momo_results_{timestamp}.json"
    results = {
        "timestamp": timestamp,
        "domain": domain,
        "reference": reference,
        "email": list(set(emails)),
        "phones": list(set(phones)),
        "source": "theHarvester + Web Search"
    }
    try:
        with open(filename, 'w') as f:
            json.dump(results, f, indent=2)
        print(f"[+] Results saved to: {filename}")
    except Exception as e:
        print(f"[!] Error saving results: {e}")

    return results



# --- Opción SOS (añadida; implementación común en sos_email.py de la raíz del paquete) ---
def _sos_import():
    import os as _os, sys as _sys
    _here = _os.path.dirname(_os.path.abspath(__file__))
    _cands = [_here,
              _os.path.dirname(_here),
              _os.path.dirname(_os.path.dirname(_here)),
              _os.path.dirname(_os.path.dirname(_os.path.dirname(_here)))]
    for _up in _cands:
        if _os.path.isfile(_os.path.join(_up, "sos_email.py")):
            if _up not in _sys.path:
                _sys.path.insert(0, _up)
            import sos_email as _m
            return _m
    raise SystemExit("No se encontro sos_email.py en la raiz del paquete paginas_amarillas_*; "
                     "ejecuta: python3 sos_email.py --sos")

def _sos_register(parser):
    _sos_import().add_sos_args(parser)

def _sos_run(args):
    return _sos_import().run_sos_cli(args)
# --- fin opción SOS ---


def main():
    parser = argparse.ArgumentParser(
        description="Search contact data and reference persons of Mr. Momo"
    )
    parser.add_argument(
        "-d", "--domain", default="mr-momo.com",
        help="Domain to search (default: mr-momo.com)"
    )
    parser.add_argument(
        "-r", "--reference", default=None,
        help="Reference person name to search for"
    )
    parser.add_argument(
        "-e", "--email", default=None,
        help="Specific email to search with"
    )
    parser.add_argument(
        "-o", "--output", default=None,
        help="Output file prefix"
    )
    parser.add_argument(
        "--top-only", action="store_true",
        help="Only show top results"
    )

    _sos_register(parser)
    args = parser.parse_args()
    if getattr(args, "sos", False) or getattr(args, "list_accounts", False):
        raise SystemExit(_sos_run(args))

    results = search_mr_momo(
        reference=args.reference,
        email=args.email,
        domain=args.domain
    )

    if args.output:
        # Could redirect output here
        print(f"[i] Output prefix: {args.output}")


if __name__ == "__main__":
    main()
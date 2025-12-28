#!/usr/bin/env python3

import os
import argparse
from core.url_analyzer import analyze_url

os.system("clear")

BANNER = r"""
 ██████╗ ██╗  ██╗██╗███████╗██╗  ██╗ ██████╗ ██╗   ██╗ █████╗ ██████╗ ██████╗
 ██╔══██╗██║  ██║██║██╔════╝██║  ██║██╔════╝ ██║   ██║██╔══██╗██╔══██╗██╔══██╗
 ██████╔╝███████║██║███████╗███████║██║  ███╗██║   ██║███████║██████╔╝██████╔╝
 ██╔═══╝ ██╔══██║██║╚════██║██╔══██║██║   ██║██║   ██║██╔══██║██╔══██╗██╔══██╗
 ██║     ██║  ██║██║███████║██║  ██║╚██████╔╝╚██████╔╝██║  ██║██║  ██║██║  ██║
 ╚═╝     ╚═╝  ╚═╝╚═╝╚══════╝╚═╝  ╚═╝ ╚═════╝  ╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═╝
--------------------------------------------------------------------------------
 Tool    : PhishGuard – Phishing Detection Tool
 Author  : Shayan Khan
 OS      : Kali Linux
--------------------------------------------------------------------------------
"""

print(BANNER)

parser = argparse.ArgumentParser(description="PhishGuard - Kali Linux Phishing Detector")
parser.add_argument("-u", "--url", help="URL to analyze", required=True)
args = parser.parse_args()

result = analyze_url(args.url)

print("[+] Analysis Report")
print(f" Target URL : {result['url']}")
print(f" Risk Score : {result['risk_score']}")
print(f" Verdict    : {result['verdict']}")
print(" Reasons    :")
for r in result["reasons"]:
    print(f"   - {r}")

#!/usr/bin/env python3
"""Mirror fde.brandmonkacademy.com landing page into ./fde-clone/"""
import os
import re
import urllib.request

OUT = "fde-clone"
BASE = "https://fde.brandmonkacademy.com"
REMOTE_ASSETS = "https://brandmonkacademy.com/assets/"

HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}

# local-path files on fde.brandmonkacademy.com
SITE_FILES = [
    "/css/styles.css?v=31",
    "/js/site-config.js?v=3",
    "/js/tracking.js?v=1",
    "/js/leads.js?v=3",
    "/site.webmanifest",
    "/sitemap.xml",
    "/llms.txt",
    "/assets/img/accreditations/mesc.png",
    "/assets/img/accreditations/nsdc.png",
    "/assets/img/faculty/ajeeth.jpg?v=1",
    "/assets/img/faculty/arun-brandmonk.jpg?v=3",
    "/assets/img/faculty/arvind-p.png",
]

# absolute assets on brandmonkacademy.com (saved under assets/)
REMOTE_FILES = [
    "assets/brand-monk-academy.png",
    "assets/fde/022c6e1b14-697c3762702f37ca94476b58_bg-fde.avif",
    "assets/fde/1ef34cec74-6aaa947a8312a9080638ecef_bg-fde-new.avif",
    "assets/fde/bu-faculty/gavaskar.jpg",
    "assets/fde/bu-faculty/punithavalli.png",
    "assets/fde/bu-faculty/rajeswari.jpg",
    "assets/img/fde-role-diagram.webp",
    "assets/img/og-fde-course-brand-monk-academy.png",
    "assets/img/favicon-bu.png",
    "assets/img/logos/accenture.svg",
    "assets/img/logos/adobe.svg",
    "assets/img/logos/anthropic.svg",
    "assets/img/logos/aws.svg",
    "assets/img/logos/capgemini.svg",
    "assets/img/logos/cognizant.svg",
    "assets/img/logos/databricks.svg",
    "assets/img/logos/deloitte.svg",
    "assets/img/logos/google.svg",
    "assets/img/logos/hcltech.svg",
    "assets/img/logos/ibm.svg",
    "assets/img/logos/infosys.svg",
    "assets/img/logos/meta.svg",
    "assets/img/logos/microsoft.svg",
    "assets/img/logos/nvidia.svg",
    "assets/img/logos/openai.svg",
    "assets/img/logos/oracle.svg",
    "assets/img/logos/palantir.svg",
    "assets/img/logos/salesforce.svg",
    "assets/img/logos/sap.svg",
    "assets/img/logos/sarvam.svg",
    "assets/img/logos/servicenow.svg",
    "assets/img/logos/snowflake.svg",
    "assets/img/logos/tcs.svg",
    "assets/img/logos/wipro.svg",
]


def fetch(url, dest):
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=30) as r:
        data = r.read()
    with open(dest, "wb") as f:
        f.write(data)
    return len(data)


def main():
    os.makedirs(OUT, exist_ok=True)
    ok, fail = 0, []

    # site files (strip query string for local filename)
    for path in SITE_FILES:
        local = path.split("?")[0].lstrip("/")
        try:
            n = fetch(BASE + path, os.path.join(OUT, local))
            ok += 1
            print(f"  {n:>8}  {local}")
        except Exception as e:
            fail.append((path, e))
            print(f"  FAIL     {path}: {e}")

    # remote assets
    for path in REMOTE_FILES:
        try:
            n = fetch("https://brandmonkacademy.com/" + path, os.path.join(OUT, path))
            ok += 1
            print(f"  {n:>8}  {path}")
        except Exception as e:
            fail.append((path, e))
            print(f"  FAIL     {path}: {e}")

    # rewrite remote asset URLs in css/styles.css -> ../assets/
    css_path = os.path.join(OUT, "css", "styles.css")
    with open(css_path, "r", encoding="utf-8") as f:
        css = f.read()
    css = css.replace(REMOTE_ASSETS, "../assets/")
    with open(css_path, "w", encoding="utf-8") as f:
        f.write(css)

    # index.html: rewrite remote asset URLs -> assets/
    with open("site_index.html", "r", encoding="utf-8") as f:
        html = f.read()
    html = html.replace(REMOTE_ASSETS, "assets/")
    with open(os.path.join(OUT, "index.html"), "w", encoding="utf-8") as f:
        f.write(html)

    print(f"\nDone: {ok} files, {len(fail)} failures")
    for p, e in fail:
        print(f"  {p}: {e}")


if __name__ == "__main__":
    main()

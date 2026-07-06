#!/usr/bin/env python3
import os
import re
import sys
import argparse
import urllib.request
import urllib.parse
import xml.etree.ElementTree as ET
import subprocess

# Ensure raw/papers/ directory exists
PA_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "raw", "papers")
os.makedirs(PA_DIR, exist_ok=True)

def install_and_import(package):
    try:
        __import__(package)
    except ImportError:
        print(f"[*] Package '{package}' is required for PDF text extraction.")
        print(f"[*] Attempting to install '{package}' via pip...")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", package])
            print(f"[+] Successfully installed '{package}'.")
        except Exception as e:
            print(f"[!] Failed to install '{package}' automatically: {e}")
            print(f"[!] Please install it manually: pip install {package}")
            return False
    return True

def clean_filename(title):
    # Normalize title to lowercase, replace spaces and special chars with dash
    cleaned = title.lower()
    cleaned = re.sub(r'[^a-z0-9\s-]', '', cleaned)
    cleaned = re.sub(r'[\s-]+', '-', cleaned)
    return cleaned.strip('-')

def search_arxiv(query, sort_by="relevance", max_results=5):
    encoded_query = urllib.parse.quote(query)
    # sort_by options: relevance, lastUpdatedDate, submittedDate
    url = f"http://export.arxiv.org/api/query?search_query=all:{encoded_query}&max_results={max_results}&sortBy={sort_by}&sortOrder=descending"
    
    print(f"[*] Searching arXiv for '{query}' (sorted by {sort_by})...")
    try:
        with urllib.request.urlopen(url) as response:
            xml_data = response.read()
    except Exception as e:
        print(f"[!] Error fetching data from arXiv: {e}")
        return []

    # Parse XML response
    namespace = {'atom': 'http://www.w3.org/2005/Atom'}
    try:
        root = ET.fromstring(xml_data)
    except Exception as e:
        print(f"[!] Error parsing XML response: {e}")
        return []

    entries = []
    for entry in root.findall('atom:entry', namespace):
        title_elem = entry.find('atom:title', namespace)
        summary_elem = entry.find('atom:summary', namespace)
        id_elem = entry.find('atom:id', namespace)
        published_elem = entry.find('atom:published', namespace)
        
        authors = []
        for author in entry.findall('atom:author', namespace):
            name_elem = author.find('atom:name', namespace)
            if name_elem is not None:
                authors.append(name_elem.text.strip())
        
        pdf_url = ""
        for link in entry.findall('atom:link', namespace):
            if link.attrib.get('title') == 'pdf' or link.attrib.get('type') == 'application/pdf':
                pdf_url = link.attrib.get('href')
            elif link.attrib.get('rel') == 'alternate' and not pdf_url:
                alt_url = link.attrib.get('href')
                if 'abs' in alt_url:
                    pdf_url = alt_url.replace('abs', 'pdf') + ".pdf"

        if not pdf_url and id_elem is not None:
            arxiv_id = id_elem.text.split('/abs/')[-1].split('/pdf/')[-1].split('v')[0]
            pdf_url = f"https://arxiv.org/pdf/{arxiv_id}.pdf"

        title = title_elem.text.strip().replace('\n', ' ') if title_elem is not None else "Untitled"
        summary = summary_elem.text.strip().replace('\n', ' ') if summary_elem is not None else ""
        year = published_elem.text[:4] if published_elem is not None else "Unknown"

        entries.append({
            'title': title,
            'authors': authors,
            'year': year,
            'summary': summary,
            'pdf_url': pdf_url,
            'id': id_elem.text if id_elem is not None else ""
        })

    return entries

def download_pdf(url, filepath):
    print(f"[*] Downloading PDF from {url}...")
    headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req) as response:
            with open(filepath, 'wb') as f:
                f.write(response.read())
        print(f"[+] Downloaded PDF to {filepath}")
        return True
    except Exception as e:
        print(f"[!] Error downloading PDF: {e}")
        return False

def extract_text_from_pdf(pdf_path, txt_path):
    print(f"[*] Extracting text from PDF...")
    if not install_and_import("pypdf"):
        print("[!] pypdf is not available. Skipping text extraction.")
        return False

    try:
        import pypdf
        reader = pypdf.PdfReader(pdf_path)
        text_content = []
        for i, page in enumerate(reader.pages):
            text = page.extract_text()
            if text:
                text_content.append(f"--- PAGE {i+1} ---\n{text}")
        
        with open(txt_path, 'w', encoding='utf-8') as f:
            f.write("\n\n".join(text_content))
        print(f"[+] Extracted text saved to {txt_path}")
        return True
    except Exception as e:
        print(f"[!] Error extracting text: {e}")
        return False

def main():
    parser = argparse.ArgumentParser(description="arXiv Paper Downloader and Extractor")
    parser.add_argument("--url", help="Direct URL of the paper PDF to download")
    parser.add_argument("--title", help="Title of the paper (used for naming the file)")
    parser.add_argument("query", nargs="*", help="Query keywords for searching arXiv")
    args = parser.parse_args()

    # Non-interactive mode (Direct Download)
    if args.url and args.title:
        title_clean = clean_filename(args.title)
        pdf_path = os.path.join(PA_DIR, f"{title_clean}.pdf")
        txt_path = os.path.join(PA_DIR, f"{title_clean}.txt")
        
        print(f"[*] Non-interactive mode triggered.")
        print(f"[*] Title: {args.title}")
        print(f"[*] PDF URL: {args.url}")
        
        if download_pdf(args.url, pdf_path):
            extract_text_from_pdf(pdf_path, txt_path)
            print("\n[+] Acquisition Complete!")
            print(f"PDF_PATH:{pdf_path}")
            print(f"TXT_PATH:{txt_path}")
            sys.exit(0)
        else:
            print("[!] Download failed.")
            sys.exit(1)

    # Interactive mode
    print("=== AI Paper Recommendation & Ingestion Pipeline ===")
    query = " ".join(args.query) if args.query else ""
    if not query:
        query = input("Enter a topic or keywords of interest (e.g., 'LLM reasoning', 'State Space Models'): ").strip()
    
    if not query:
        print("[!] Topic query cannot be empty.")
        sys.exit(1)

    print("\nSelect Sorting Option:")
    print("1. Relevance (Default)")
    print("2. Last Updated Date")
    print("3. Submitted Date")
    sort_choice = input("Choice (1-3): ").strip()
    sort_by = "relevance"
    if sort_choice == "2":
        sort_by = "lastUpdatedDate"
    elif sort_choice == "3":
        sort_by = "submittedDate"

    results = search_arxiv(query, sort_by=sort_by)
    if not results:
        print("[-] No papers found for your topic on arXiv.")
        sys.exit(0)

    print(f"\n[+] Found {len(results)} matching papers:")
    for idx, paper in enumerate(results):
        authors_str = ", ".join(paper['authors'][:3])
        if len(paper['authors']) > 3:
            authors_str += " et al."
        print(f"\n[{idx + 1}] {paper['title']}")
        print(f"    Authors: {authors_str} | Year: {paper['year']}")
        summary_short = paper['summary'][:200] + "..." if len(paper['summary']) > 200 else paper['summary']
        print(f"    Abstract: {summary_short}")

    while True:
        choice = input("\nSelect a paper number to ingest (or 'q' to quit): ").strip()
        if choice.lower() == 'q':
            print("[*] Exiting.")
            sys.exit(0)
        try:
            val = int(choice)
            if 1 <= val <= len(results):
                selected = results[val - 1]
                break
            else:
                print(f"[!] Please enter a number between 1 and {len(results)}.")
        except ValueError:
            print("[!] Invalid input. Enter a number or 'q'.")

    title_clean = clean_filename(selected['title'])
    pdf_filename = f"{title_clean}.pdf"
    txt_filename = f"{title_clean}.txt"
    
    pdf_path = os.path.join(PA_DIR, pdf_filename)
    txt_path = os.path.join(PA_DIR, txt_filename)

    if download_pdf(selected['pdf_url'], pdf_path):
        extract_text_from_pdf(pdf_path, txt_path)
        print("\n" + "="*50)
        print("[+] Paper acquisition complete!")
        print(f"    PDF: raw/papers/{pdf_filename}")
        print(f"    TXT: raw/papers/{txt_filename}")
        print("="*50)
        print("\n[*] Next Step:")
        print("Copy and paste the command below to Antigravity (this chat) to analyze and ingest the paper into your Knowledge Graph:")
        print(f"\nIngest this paper: raw/papers/{pdf_filename}")
        print("="*50 + "\n")
    else:
        print("[!] Failed to download the PDF.")

if __name__ == "__main__":
    main()

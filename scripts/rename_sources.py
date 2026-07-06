import os
import re

# Source notes definition with year and journal mappings
source_mappings = {
    "The 2025 AI Agent Index": {
        "year": 2026,
        "journal": "FAccT"
    },
    "Agentic AI Systems in the Age of Generative Models": {
        "year": 2026,
        "journal": "AI Review"
    },
    "Agentic AI for Intent-Based Industrial Automation": {
        "year": 2025,
        "journal": "arXiv"
    },
    "Agentic AI in Engineering and Manufacturing": {
        "year": 2026,
        "journal": "arXiv"
    },
    "Causal Inference with Large Language Model — A Survey": {
        "year": 2025,
        "journal": "NAACL Findings"
    },
    "Exploring Agentic Visual Analytics": {
        "year": 2026,
        "journal": "TVCG"
    },
    "From Large AI Models to Agentic AI": {
        "year": 2026,
        "journal": "IEEE JSAC"
    },
    "Levels of AGI": {
        "year": 2024,
        "journal": "ICML"
    },
    "SHAP-based Explanations are Sensitive to Feature Representation": {
        "year": 2025,
        "journal": "FAccT"
    },
    "The Role of Agentic AI in Healthcare": {
        "year": 2026,
        "journal": "npj Digital Medicine"
    },
    "The Shift to Agentic AI": {
        "year": 2026,
        "journal": "arXiv"
    }
}

wiki_dir = "/Users/ygsong/MYPROJECTS/my_wiki/wiki"
sources_dir = os.path.join(wiki_dir, "sources")

# 1. Rename files and update internal metadata of source notes
for old_title, meta in source_mappings.items():
    year = meta["year"]
    journal = meta["journal"]
    new_title = f"({year}) {old_title}"
    
    old_file_path = os.path.join(sources_dir, f"{old_title}.md")
    new_file_path = os.path.join(sources_dir, f"{new_title}.md")
    
    if os.path.exists(old_file_path):
        print(f"[*] Processing: {old_title} -> {new_title}")
        with open(old_file_path, "r", encoding="utf-8") as f:
            content = f.read()
        
        # Insert journal field and update title in YAML frontmatter
        content = re.sub(
            rf"title:\s*['\"]?{re.escape(old_title)}['\"]?",
            f'title: "{new_title}"',
            content
        )
        
        # Insert journal field after title or year
        if "journal:" not in content:
            content = re.sub(
                r"(year:\s*\d+)",
                rf"\1\njournal: \"{journal}\"",
                content
            )
            
        # Update H1
        content = re.sub(
            rf"#\s+{re.escape(old_title)}",
            f"# {new_title}",
            content
        )
        
        # Write temporary contents to the new file
        with open(new_file_path, "w", encoding="utf-8") as f:
            f.write(content)
            
        # Remove old file
        os.remove(old_file_path)
        print(f"[+] Renamed and updated file to: {new_title}.md")
    else:
        print(f"[!] File not found or already renamed: {old_file_path}")

# 2. Globally update all cross-reference wikilinks in all markdown files in wiki/
all_md_files = []
for root, dirs, files in os.walk(wiki_dir):
    for file in files:
        if file.endswith(".md"):
            all_md_files.append(os.path.join(root, file))

# Add WIKI_GUIDE itself to the replacement targets to update example templates
guide_path = "/Users/ygsong/MYPROJECTS/my_wiki/WIKI_GUIDE.md"
if os.path.exists(guide_path):
    all_md_files.append(guide_path)

for md_file in all_md_files:
    with open(md_file, "r", encoding="utf-8") as f:
        file_content = f.read()
        
    original_content = file_content
    for old_title, meta in source_mappings.items():
        year = meta["year"]
        new_title = f"({year}) {old_title}"
        
        # Match [[old_title]] and replace with [[(year) old_title]]
        # Handle cases like [[old_title]] -> [[new_title]]
        # Handle cases like [[old_title|alias]] -> [[new_title|alias]]
        pattern = rf"\[\[{re.escape(old_title)}(\|[^\]]+)?\]\]"
        
        def replace_link(match):
            alias = match.group(1) if match.group(1) else ""
            return f"[[{new_title}{alias}]]"
            
        file_content = re.sub(pattern, replace_link, file_content)
        
    if file_content != original_content:
        with open(md_file, "w", encoding="utf-8") as f:
            f.write(file_content)
        print(f"[+] Globally updated links in: {os.path.basename(md_file)}")

print("[*] All source notes successfully renamed and cross-references updated.")

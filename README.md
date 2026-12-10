PDF Research Analysis Skill for Claude Code
A reusable Claude Code skill that enables:

PDF reading
Text extraction
Table extraction
Metadata extraction
Research paper review
Literature survey assistance
Methodology analysis
Identification of research gaps
Automatic generation of summaries
Installation
git clone https://github.com/yourname/pdf-research-skill.git

cd pdf-research-skill

pip install -r requirements.txt
Extract Content
python scripts/extract_pdf.py paper.pdf
Output:

output/
 ├── metadata.json
 ├── extracted_text.md
 └── tables.json
Ask Claude
Example:

"Review the extracted paper and identify:

Contributions
Research gaps
Limitations
Future work"
Claude can read:

output/extracted_text.md
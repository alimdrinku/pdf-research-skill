import pathlib

text_file = pathlib.Path(
    "output/extracted_text.md"
)

content = text_file.read_text(
    encoding="utf-8"
)

prompt = f"""
Analyze the following research paper.

Provide:

1. Research Problem

2. Main Contributions

3. Methodology

4. Evaluation Approach

5. Key Results

6. Strengths

7. Weaknesses

8. Identified Research Gaps

9. Future Work Opportunities

10. Publication Readiness

Paper Content:

{content[:100000]}
"""

print(prompt)
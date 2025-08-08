import markdown
from pathlib import Path
import pdfkit

lessons_dir = Path("lessons")
pdf_dir = Path("resources/pdfs")
pdf_dir.mkdir(exist_ok=True)

for md_file in lessons_dir.glob("*.md"):
    html_content = markdown.markdown(md_file.read_text(), output_format='html5')
    output_file = pdf_dir / f"{md_file.stem}.pdf"
    pdfkit.from_string(html_content, str(output_file))
    print(f"✅ Exported {output_file}")

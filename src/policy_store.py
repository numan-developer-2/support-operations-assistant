import re
from pathlib import Path
from typing import List, Dict
from pydantic import BaseModel

class PolicyChunk(BaseModel):
    id: str
    title: str
    section_title: str
    content: str
    file_name: str

def load_policies(policies_dir: Path) -> List[PolicyChunk]:
    chunks = []
    for file_path in policies_dir.glob("*.md"):
        content = file_path.read_text(encoding="utf-8")
        
        # Extract main title
        title_match = re.search(r"^# (.+)$", content, re.MULTILINE)
        title = title_match.group(1) if title_match else file_path.stem
        
        # Split by ## headers
        sections = re.split(r"\n## ", content)
        # First part is usually the title, skip it if it doesn't have a section ID
        for section in sections:
            # Match "ID: Title" pattern
            match = re.match(r"^([A-Z]{3}-\d{2}): (.+)\n([\s\S]+)$", section.strip())
            if match:
                chunks.append(PolicyChunk(
                    id=match.group(1),
                    title=title,
                    section_title=match.group(2),
                    content=match.group(3).strip(),
                    file_name=file_path.name
                ))
    return chunks

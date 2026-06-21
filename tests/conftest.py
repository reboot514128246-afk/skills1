import sys
from pathlib import Path

# Add relevant skill script directories to sys.path
repo_root = Path(__file__).parent.parent
sys.path.append(str(repo_root / "skills" / "docx" / "scripts" / "office"))
sys.path.append(str(repo_root / "skills" / "docx" / "scripts" / "office" / "helpers"))
sys.path.append(str(repo_root / "skills" / "pdf" / "scripts"))
sys.path.append(str(repo_root / "skills" / "slack-gif-creator" / "core"))
sys.path.append(str(repo_root / "skills" / "docx" / "scripts"))

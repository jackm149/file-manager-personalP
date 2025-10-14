from __future__ import annotations  # allows referencing Folder before it's defined
from dataclasses import dataclass, field
from typing import List, Optional
from file import File

@dataclass
class Folder:
    name: str
    files: List[File] = field(default_factory=list)
    subfolders: List[Folder] = field(default_factory=list)
    parent: Optional[Folder] = None

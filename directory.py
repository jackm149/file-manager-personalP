from dataclasses import dataclass, field
from folder import Folder

@dataclass
class Directory:
    root: Folder = field(default_factory=lambda: Folder(name="root"))

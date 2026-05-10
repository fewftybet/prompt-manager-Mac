"""标签模型"""

from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Tag:
    """标签模型"""
    id: int = 0
    name: str = ""
    color: str = "#3B82F6"
    created_at: Optional[datetime] = None
    
    def to_dict(self) -> dict:
        return {
            'id': self.id,
            'name': self.name,
            'color': self.color,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'Tag':
        created_at = None
        if data.get('created_at'):
            created_at = datetime.fromisoformat(data['created_at'])
        return cls(
            id=data.get('id', 0),
            name=data.get('name', ''),
            color=data.get('color', '#3B82F6'),
            created_at=created_at
        )

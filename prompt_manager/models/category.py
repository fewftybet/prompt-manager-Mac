"""分类模型"""

from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional


@dataclass
class Category:
    """分类模型"""
    id: int = 0
    name: str = ""
    color: str = "#3B82F6"
    icon: str = "📁"
    sort_order: int = 0
    created_at: Optional[datetime] = None
    
    def to_dict(self) -> dict:
        return {
            'id': self.id,
            'name': self.name,
            'color': self.color,
            'icon': self.icon,
            'sort_order': self.sort_order,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'Category':
        created_at = None
        if data.get('created_at'):
            created_at = datetime.fromisoformat(data['created_at'])
        return cls(
            id=data.get('id', 0),
            name=data.get('name', ''),
            color=data.get('color', '#3B82F6'),
            icon=data.get('icon', '📁'),
            sort_order=data.get('sort_order', 0),
            created_at=created_at
        )

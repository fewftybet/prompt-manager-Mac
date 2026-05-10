"""数据模型定义"""

from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional, List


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


@dataclass
class Prompt:
    """提示词模型"""
    id: int = 0
    title: str = ""
    content: str = ""
    description: str = ""
    category_id: int = 0
    tags: List[int] = field(default_factory=list)
    is_favorite: bool = False
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    
    def to_dict(self) -> dict:
        return {
            'id': self.id,
            'title': self.title,
            'content': self.content,
            'description': self.description,
            'category_id': self.category_id,
            'tags': self.tags,
            'is_favorite': self.is_favorite,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'Prompt':
        created_at = None
        updated_at = None
        if data.get('created_at'):
            created_at = datetime.fromisoformat(data['created_at'])
        if data.get('updated_at'):
            updated_at = datetime.fromisoformat(data['updated_at'])
        return cls(
            id=data.get('id', 0),
            title=data.get('title', ''),
            content=data.get('content', ''),
            description=data.get('description', ''),
            category_id=data.get('category_id', 0),
            tags=data.get('tags', []),
            is_favorite=data.get('is_favorite', False),
            created_at=created_at,
            updated_at=updated_at
        )

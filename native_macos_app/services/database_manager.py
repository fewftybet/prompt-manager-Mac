"""
数据库管理模块
使用 SQLite 进行数据持久化
"""

import objc
from Foundation import NSObject, NSDate
import sqlite3

# 修复 super() 问题
from datetime import datetime
from pathlib import Path
from typing import List, Optional, Dict, Any
import json


class DatabaseManager(NSObject):
    """数据库管理类"""
    
    def init(self):
        """初始化数据库连接"""
        self = objc.super(DatabaseManager, self).init()
        if self:
            # 默认存储在用户数据目录
            data_dir = Path.home() / "Library" / "Application Support" / "PromptManager"
            data_dir.mkdir(parents=True, exist_ok=True)
            db_path = str(data_dir / "prompts.db")
            
            self.db_path = db_path
            self.conn = None
            self.cursor = None
            self._connect()
            self._create_tables()
            self._init_default_data()
        
        return self
    
    def _connect(self):
        """建立数据库连接"""
        self.conn = sqlite3.connect(self.db_path, check_same_thread=False)
        self.conn.row_factory = sqlite3.Row
        self.cursor = self.conn.cursor()
    
    def _create_tables(self):
        """创建数据表"""
        # 创建分类表
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS categories (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL UNIQUE,
                color TEXT NOT NULL DEFAULT '#3B82F6',
                icon TEXT DEFAULT '📁',
                sort_order INTEGER DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # 创建提示词表
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS prompts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                content TEXT NOT NULL,
                description TEXT,
                category_id INTEGER NOT NULL,
                is_favorite INTEGER DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (category_id) REFERENCES categories(id)
            )
        ''')
        
        # 创建标签表
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS tags (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL UNIQUE,
                color TEXT DEFAULT '#3B82F6',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # 创建提示词 - 标签关联表
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS prompt_tags (
                prompt_id INTEGER NOT NULL,
                tag_id INTEGER NOT NULL,
                PRIMARY KEY (prompt_id, tag_id),
                FOREIGN KEY (prompt_id) REFERENCES prompts(id) ON DELETE CASCADE,
                FOREIGN KEY (tag_id) REFERENCES tags(id) ON DELETE CASCADE
            )
        ''')
        
        self.conn.commit()
    
    def _init_default_data(self):
        """初始化默认数据"""
        self.cursor.execute("SELECT COUNT(*) FROM categories")
        count = self.cursor.fetchone()[0]
        
        if count == 0:
            default_categories = [
                ('工作', '#3B82F6', '💼', 0),
                ('学习', '#10B981', '📚', 1),
                ('创意', '#F59E0B', '💡', 2),
                ('生活', '#EC4899', '🏠', 3),
                ('其他', '#6B7280', '📝', 4),
            ]
            
            self.cursor.executemany(
                "INSERT INTO categories (name, color, icon, sort_order) VALUES (?, ?, ?, ?)",
                default_categories
            )
            self.conn.commit()
    
    # ==================== 分类操作 ====================
    
    def create_category(self, name, color='#3B82F6', icon='📁', sort_order=0):
        """创建分类"""
        self.cursor.execute(
            "INSERT INTO categories (name, color, icon, sort_order) VALUES (?, ?, ?, ?)",
            (name, color, icon, sort_order)
        )
        self.conn.commit()
        return self.cursor.lastrowid
    
    def get_all_categories(self):
        """获取所有分类"""
        self.cursor.execute("SELECT * FROM categories ORDER BY sort_order, name")
        return self.cursor.fetchall()
    
    def get_category(self, category_id):
        """获取分类"""
        self.cursor.execute("SELECT * FROM categories WHERE id = ?", (category_id,))
        return self.cursor.fetchone()
    
    def update_category(self, category_id, name=None, color=None, icon=None, sort_order=None):
        """更新分类"""
        updates = []
        values = []
        
        if name is not None:
            updates.append("name = ?")
            values.append(name)
        if color is not None:
            updates.append("color = ?")
            values.append(color)
        if icon is not None:
            updates.append("icon = ?")
            values.append(icon)
        if sort_order is not None:
            updates.append("sort_order = ?")
            values.append(sort_order)
        
        if not updates:
            return False
        
        values.append(category_id)
        self.cursor.execute(
            f"UPDATE categories SET {', '.join(updates)} WHERE id = ?",
            values
        )
        self.conn.commit()
        return self.cursor.rowcount > 0
    
    def delete_category(self, category_id):
        """删除分类"""
        self.cursor.execute("DELETE FROM categories WHERE id = ?", (category_id,))
        self.conn.commit()
        return self.cursor.rowcount > 0
    
    # ==================== 提示词操作 ====================
    
    def create_prompt(self, title, content, category_id, description="", is_favorite=False):
        """创建提示词"""
        now = datetime.now().isoformat()
        self.cursor.execute(
            """INSERT INTO prompts (title, content, description, category_id, is_favorite, created_at, updated_at)
               VALUES (?, ?, ?, ?, ?, ?, ?)""",
            (title, content, description, category_id, 1 if is_favorite else 0, now, now)
        )
        prompt_id = self.cursor.lastrowid
        self.conn.commit()
        return prompt_id
    
    def get_prompt(self, prompt_id):
        """获取提示词"""
        self.cursor.execute("SELECT * FROM prompts WHERE id = ?", (prompt_id,))
        return self.cursor.fetchone()
    
    def get_all_prompts(self):
        """获取所有提示词"""
        self.cursor.execute("SELECT * FROM prompts ORDER BY updated_at DESC")
        return self.cursor.fetchall()
    
    def get_prompts_by_category(self, category_id):
        """按分类获取提示词"""
        self.cursor.execute(
            "SELECT * FROM prompts WHERE category_id = ? ORDER BY updated_at DESC",
            (category_id,)
        )
        return self.cursor.fetchall()
    
    def get_favorite_prompts(self):
        """获取收藏的提示词"""
        self.cursor.execute("SELECT * FROM prompts WHERE is_favorite = 1 ORDER BY updated_at DESC")
        return self.cursor.fetchall()
    
    def search_prompts(self, keyword):
        """搜索提示词"""
        search_pattern = f"%{keyword}%"
        self.cursor.execute(
            """SELECT * FROM prompts 
               WHERE title LIKE ? OR content LIKE ? OR description LIKE ?
               ORDER BY updated_at DESC""",
            (search_pattern, search_pattern, search_pattern)
        )
        return self.cursor.fetchall()
    
    def update_prompt(self, prompt_id, title=None, content=None, description=None,
                     category_id=None, is_favorite=None):
        """更新提示词"""
        updates = []
        values = []
        
        if title is not None:
            updates.append("title = ?")
            values.append(title)
        if content is not None:
            updates.append("content = ?")
            values.append(content)
        if description is not None:
            updates.append("description = ?")
            values.append(description)
        if category_id is not None:
            updates.append("category_id = ?")
            values.append(category_id)
        if is_favorite is not None:
            updates.append("is_favorite = ?")
            values.append(1 if is_favorite else 0)
        
        updates.append("updated_at = ?")
        values.append(datetime.now().isoformat())
        
        if not updates:
            return False
        
        values.append(prompt_id)
        self.cursor.execute(
            f"UPDATE prompts SET {', '.join(updates)} WHERE id = ?",
            values
        )
        self.conn.commit()
        return self.cursor.rowcount > 0
    
    def delete_prompt(self, prompt_id):
        """删除提示词"""
        self.cursor.execute("DELETE FROM prompts WHERE id = ?", (prompt_id,))
        self.conn.commit()
        return self.cursor.rowcount > 0
    
    # ==================== 标签操作 ====================
    
    def create_tag(self, name, color='#3B82F6'):
        """创建标签"""
        self.cursor.execute("INSERT INTO tags (name, color) VALUES (?, ?)", (name, color))
        self.conn.commit()
        return self.cursor.lastrowid
    
    def get_all_tags(self):
        """获取所有标签"""
        self.cursor.execute("SELECT * FROM tags ORDER BY name")
        return self.cursor.fetchall()
    
    def delete_tag(self, tag_id):
        """删除标签"""
        self.cursor.execute("DELETE FROM tags WHERE id = ?", (tag_id,))
        self.conn.commit()
        return self.cursor.rowcount > 0
    
    # ==================== 数据导入导出 ====================
    
    def export_data(self):
        """导出数据"""
        categories = self.get_all_categories()
        prompts = self.get_all_prompts()
        tags = self.get_all_tags()
        
        data = {
            'categories': [dict(cat) for cat in categories],
            'prompts': [dict(p) for p in prompts],
            'tags': [dict(t) for t in tags]
        }
        return data
    
    def import_data(self, data):
        """导入数据"""
        try:
            # 导入分类
            for cat_data in data.get('categories', []):
                if cat_data.get('name'):
                    try:
                        self.create_category(
                            name=cat_data['name'],
                            color=cat_data.get('color', '#3B82F6'),
                            icon=cat_data.get('icon', '📁'),
                            sort_order=cat_data.get('sort_order', 0)
                        )
                    except sqlite3.IntegrityError:
                        pass
            
            # 导入标签
            for tag_data in data.get('tags', []):
                if tag_data.get('name'):
                    try:
                        self.create_tag(
                            name=tag_data['name'],
                            color=tag_data.get('color', '#3B82F6')
                        )
                    except sqlite3.IntegrityError:
                        pass
            
            # 导入提示词
            for prompt_data in data.get('prompts', []):
                if prompt_data.get('title') and prompt_data.get('content'):
                    self.create_prompt(
                        title=prompt_data['title'],
                        content=prompt_data['content'],
                        category_id=prompt_data.get('category_id', 1),
                        description=prompt_data.get('description', ''),
                        is_favorite=prompt_data.get('is_favorite', False)
                    )
            
            return True
        except Exception as e:
            print(f"导入数据失败：{e}")
            return False
    
    def close(self):
        """关闭数据库连接"""
        if self.conn:
            self.conn.close()

"""数据库测试"""

import unittest
import os
import tempfile
from pathlib import Path

from prompt_manager.database import Database


class TestDatabase(unittest.TestCase):
    """数据库测试类"""
    
    def setUp(self):
        """测试前准备"""
        # 创建临时数据库
        self.temp_db = tempfile.NamedTemporaryFile(delete=False, suffix='.db')
        self.db_path = self.temp_db.name
        self.temp_db.close()
        self.db = Database(self.db_path)
    
    def tearDown(self):
        """测试后清理"""
        self.db.close()
        os.unlink(self.db_path)
    
    def test_create_category(self):
        """测试创建分类"""
        category_id = self.db.create_category("测试分类", "#FF0000", "📁")
        self.assertIsNotNone(category_id)
        
        category = self.db.get_category(category_id)
        self.assertIsNotNone(category)
        self.assertEqual(category.name, "测试分类")
        self.assertEqual(category.color, "#FF0000")
    
    def test_get_all_categories(self):
        """测试获取所有分类"""
        categories = self.db.get_all_categories()
        self.assertGreater(len(categories), 0)
    
    def test_update_category(self):
        """测试更新分类"""
        category_id = self.db.create_category("原始分类")
        self.db.update_category(category_id, name="更新后的分类", color="#00FF00")
        
        category = self.db.get_category(category_id)
        self.assertEqual(category.name, "更新后的分类")
        self.assertEqual(category.color, "#00FF00")
    
    def test_delete_category(self):
        """测试删除分类"""
        category_id = self.db.create_category("待删除分类")
        result = self.db.delete_category(category_id)
        self.assertTrue(result)
        
        category = self.db.get_category(category_id)
        self.assertIsNone(category)
    
    def test_create_prompt(self):
        """测试创建提示词"""
        prompt_id = self.db.create_prompt(
            title="测试提示词",
            content="这是测试内容",
            category_id=1,
            description="测试描述"
        )
        self.assertIsNotNone(prompt_id)
        
        prompt = self.db.get_prompt(prompt_id)
        self.assertIsNotNone(prompt)
        self.assertEqual(prompt.title, "测试提示词")
        self.assertEqual(prompt.content, "这是测试内容")
    
    def test_get_all_prompts(self):
        """测试获取所有提示词"""
        prompts = self.db.get_all_prompts()
        self.assertIsInstance(prompts, list)
    
    def test_search_prompts(self):
        """测试搜索提示词"""
        prompt_id = self.db.create_prompt(
            title="唯一测试标题",
            content="唯一测试内容",
            category_id=1
        )
        
        results = self.db.search_prompts("唯一测试")
        self.assertGreater(len(results), 0)
        self.assertTrue(any(p.id == prompt_id for p in results))
    
    def test_update_prompt(self):
        """测试更新提示词"""
        prompt_id = self.db.create_prompt(
            title="原始标题",
            content="原始内容",
            category_id=1
        )
        
        self.db.update_prompt(
            prompt_id,
            title="更新后的标题",
            content="更新后的内容"
        )
        
        prompt = self.db.get_prompt(prompt_id)
        self.assertEqual(prompt.title, "更新后的标题")
        self.assertEqual(prompt.content, "更新后的内容")
    
    def test_delete_prompt(self):
        """测试删除提示词"""
        prompt_id = self.db.create_prompt(
            title="待删除提示词",
            content="待删除内容",
            category_id=1
        )
        
        result = self.db.delete_prompt(prompt_id)
        self.assertTrue(result)
        
        prompt = self.db.get_prompt(prompt_id)
        self.assertIsNone(prompt)
    
    def test_favorite_prompts(self):
        """测试收藏功能"""
        prompt_id = self.db.create_prompt(
            title="收藏测试",
            content="收藏内容",
            category_id=1,
            is_favorite=True
        )
        
        favorites = self.db.get_favorite_prompts()
        self.assertGreater(len(favorites), 0)
        self.assertTrue(any(p.id == prompt_id for p in favorites))
    
    def test_export_import_data(self):
        """测试数据导入导出"""
        # 导出数据
        export_data = self.db.export_data()
        self.assertIn('categories', export_data)
        self.assertIn('prompts', export_data)
        self.assertIn('tags', export_data)
        
        # 导入数据
        import_data = {
            'categories': [
                {'name': '导入分类 1', 'color': '#FF0000', 'icon': '📁'},
                {'name': '导入分类 2', 'color': '#00FF00', 'icon': '📂'}
            ],
            'prompts': [
                {
                    'title': '导入提示词',
                    'content': '导入内容',
                    'category_id': 1,
                    'description': '导入描述',
                    'is_favorite': False,
                    'tags': []
                }
            ],
            'tags': [
                {'name': '导入标签', 'color': '#0000FF'}
            ]
        }
        
        result = self.db.import_data(import_data)
        self.assertTrue(result)


if __name__ == '__main__':
    unittest.main()

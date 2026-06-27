# sqlite_to_json.py
import json
import os
import sqlite3

class SQLite2JSON:
    """
    通用 SQLite / 数据字典转 JSON 工具
    """
    
    @staticmethod
    def export_data(data: list, output_filepath: str, ensure_ascii: bool = False, indent: int = 4):
        """
        将现成的字典列表转换为 JSON 文件
        :param data: 数据列表 (List of Dicts)
        :param output_filepath: 输出的文件路径
        :param ensure_ascii: 是否强制 ASCII (处理中文通常设为 False)
        :param indent: JSON 缩进空格数
        """
        if not data:
            print(f"⚠️ 传入的数据为空，取消导出: {output_filepath}")
            return False

        # 确保输出目录存在
        os.makedirs(os.path.dirname(output_filepath) or '.', exist_ok=True)
        
        with open(output_filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=ensure_ascii, indent=indent)
            
        print(f"✅ 成功导出 JSON 文件: {output_filepath} (共 {len(data)} 条数据)")
        return True

    @staticmethod
    def export_from_query(db_path: str, query: str, output_filepath: str, params: tuple = ()):
        """
        (扩展功能) 直接传入 SQL 查询语句，一键导出为 JSON
        :param db_path: SQLite 数据库路径
        :param query: SQL 查询语句
        :param output_filepath: 输出的 JSON 文件路径
        :param params: SQL 语句中的参数元组
        """
        conn = sqlite3.connect(db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        try:
            cursor.execute(query, params)
            data = [dict(row) for row in cursor.fetchall()]
            return SQLite2JSON.export_data(data, output_filepath)
        except Exception as e:
            print(f"❌ 导出失败: {e}")
            return False
        finally:
            cursor.close()
            conn.close()
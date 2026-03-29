"""数据库模块"""

import sqlite3
import json
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional


class ContentDatabase:
    """内容数据库"""
    
    def __init__(self, db_path: str = None):
        if db_path is None:
            db_path = Path(__file__).parent.parent / "data" / "content.db"
        
        self.db_path = str(db_path)
        Path(db_path).parent.mkdir(parents=True, exist_ok=True)
        
        self._init_db()
    
    def _init_db(self):
        """初始化数据库"""
        conn = sqlite3.connect(self.db_path)
        cur = conn.cursor()
        
        # 创建内容表
        cur.execute("""
            CREATE TABLE IF NOT EXISTS content (
                id TEXT PRIMARY KEY,
                platform TEXT NOT NULL,
                topic TEXT,
                title TEXT,
                body TEXT,
                image_path TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        # 创建评估表
        cur.execute("""
            CREATE TABLE IF NOT EXISTS evaluations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                content_id TEXT,
                likes INTEGER DEFAULT 0,
                collects INTEGER DEFAULT 0,
                comments INTEGER DEFAULT 0,
                shares INTEGER DEFAULT 0,
                views INTEGER DEFAULT 0,
                score REAL DEFAULT 0,
                evaluated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (content_id) REFERENCES content(id)
            )
        """)
        
        # 创建进化记录表
        cur.execute("""
            CREATE TABLE IF NOT EXISTS evolution_log (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                trigger TEXT,
                analysis TEXT,
                suggestions TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        conn.commit()
        conn.close()
    
    def save_content(self, content_id: str, platform: str, topic: str,
                    title: str, body: str, image_path: str = None):
        """保存内容"""
        conn = sqlite3.connect(self.db_path)
        cur = conn.cursor()
        
        cur.execute("""
            INSERT OR REPLACE INTO content 
            (id, platform, topic, title, body, image_path)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (content_id, platform, topic, title, body, image_path))
        
        conn.commit()
        conn.close()
    
    def save_evaluation(self, content_id: str, metrics: dict, score: float):
        """保存评估"""
        conn = sqlite3.connect(self.db_path)
        cur = conn.cursor()
        
        cur.execute("""
            INSERT INTO evaluations 
            (content_id, likes, collects, comments, shares, views, score)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            content_id,
            metrics.get("likes", 0),
            metrics.get("collects", 0),
            metrics.get("comments", 0),
            metrics.get("shares", 0),
            metrics.get("views", 0),
            score
        ))
        
        conn.commit()
        conn.close()
    
    def get_stats(self) -> dict:
        """获取统计信息"""
        conn = sqlite3.connect(self.db_path)
        cur = conn.cursor()
        
        cur.execute("SELECT COUNT(*) FROM content")
        total = cur.fetchone()[0]
        
        cur.execute("SELECT AVG(score) FROM evaluations WHERE score > 0")
        avg_score = cur.fetchone()[0] or 0
        
        cur.execute("SELECT MAX(score) FROM evaluations")
        max_score = cur.fetchone()[0] or 0
        
        conn.close()
        
        return {
            "total": total,
            "avg_score": round(avg_score, 2),
            "max_score": max_score
        }
    
    def get_extreme_samples(self, limit: int = 5) -> dict:
        """获取极值样本（最高分和最低分）"""
        conn = sqlite3.connect(self.db_path)
        cur = conn.cursor()
        
        # 最高分
        cur.execute("""
            SELECT c.id, c.topic, c.title, e.score, e.likes, e.collects, e.comments
            FROM content c
            JOIN evaluations e ON c.id = e.content_id
            ORDER BY e.score DESC
            LIMIT ?
        """, (limit,))
        
        top = []
        for row in cur.fetchall():
            top.append({
                "id": row[0],
                "topic": row[1],
                "title": row[2],
                "score": row[3],
                "likes": row[4],
                "collects": row[5],
                "comments": row[6]
            })
        
        # 最低分
        cur.execute("""
            SELECT c.id, c.topic, c.title, e.score, e.likes, e.collects, e.comments
            FROM content c
            JOIN evaluations e ON c.id = e.content_id
            WHERE e.score > 0
            ORDER BY e.score ASC
            LIMIT ?
        """, (limit,))
        
        bottom = []
        for row in cur.fetchall():
            bottom.append({
                "id": row[0],
                "topic": row[1],
                "title": row[2],
                "score": row[3],
                "likes": row[4],
                "collects": row[5],
                "comments": row[6]
            })
        
        conn.close()
        
        return {"top": top, "bottom": bottom}
    
    def get_recent_content(self, limit: int = 10) -> List[dict]:
        """获取最近内容"""
        conn = sqlite3.connect(self.db_path)
        cur = conn.cursor()
        
        cur.execute("""
            SELECT c.id, c.platform, c.topic, c.title, c.created_at,
                   e.score, e.likes, e.collects, e.comments
            FROM content c
            LEFT JOIN evaluations e ON c.id = e.content_id
            ORDER BY c.created_at DESC
            LIMIT ?
        """, (limit,))
        
        results = []
        for row in cur.fetchall():
            results.append({
                "id": row[0],
                "platform": row[1],
                "topic": row[2],
                "title": row[3],
                "created_at": row[4],
                "score": row[5] or 0,
                "likes": row[6] or 0,
                "collects": row[7] or 0,
                "comments": row[8] or 0,
            })
        
        conn.close()
        return results

#!/usr/bin/env python3
"""项目验证脚本 - 检查所有导入是否正常"""
import sys
from pathlib import Path

# 添加项目根目录到 Python 路径
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

def check_imports():
    """检查所有模块导入"""
    print("开始检查项目结构...")

    try:
        print("\n1. 检查配置模块...")
        from app.config import settings
        print("   ✓ app.config 导入成功")

        print("\n2. 检查数据库模块...")
        from app.db.database import Base, async_engine, AsyncSessionLocal, get_db
        print("   ✓ app.db.database 导入成功")

        print("\n3. 检查数据模型...")
        from app.models import TarotCard, Spread, Reading
        print("   ✓ app.models.TarotCard 导入成功")
        print("   ✓ app.models.Spread 导入成功")
        print("   ✓ app.models.Reading 导入成功")

        print("\n4. 检查 Pydantic Schemas...")
        from app.schemas import (
            CardBase, CardCreate, CardInDB, CardResponse,
            SpreadBase, SpreadCreate, SpreadInDB, SpreadResponse,
            ReadingCreate, ReadingInDB, ReadingResponse
        )
        print("   ✓ app.schemas.card 导入成功")
        print("   ✓ app.schemas.spread 导入成功")
        print("   ✓ app.schemas.reading 导入成功")

        print("\n5. 检查 FastAPI 应用...")
        from app.main import app
        print("   ✓ app.main 导入成功")
        print(f"   ✓ API Title: {app.title}")
        print(f"   ✓ API Version: {app.version}")

        print("\n" + "="*50)
        print("所有模块导入成功! 项目结构验证通过!")
        print("="*50)

        return True

    except ImportError as e:
        print(f"\n导入错误: {e}")
        return False
    except Exception as e:
        print(f"\n未知错误: {e}")
        return False

if __name__ == "__main__":
    success = check_imports()
    sys.exit(0 if success else 1)

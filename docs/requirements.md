# TarotCards - 塔罗牌AI占卜平台需求文档

## 一、项目概述

### 1.1 项目背景
基于市场调研，30岁以下年轻人中62.05%有过塔罗牌占卜经历。AI塔罗占卜结合了传统塔罗文化与现代AI技术，能够提供24/7不间断、个性化的占卜服务。

### 1.2 项目目标
打造一个沉浸式、仪式感强、解读专业的AI塔罗占卜平台，支持多端扩展。

### 1.3 项目定位
- 核心价值：专业AI解读 + 沉浸式体验 + 3D动效
- 目标用户：18-35岁对塔罗牌感兴趣的用户
- 差异化：仪式感最强、解读最专业、动效最精美

---

## 二、竞品分析

### 2.1 主要竞品

| 竞品 | 核心特色 | 商业模式 | 可借鉴点 |
|------|----------|----------|----------|
| AI塔罗助手 | 近百种牌阵、R1深度思考 | 免费+付费 | 牌阵丰富度 |
| Tarotap | 智能牌阵推荐、追问机制 | NT$300/月 VIP | 上下文记忆、追问 |
| Quin | 仪式感最强、轮盘抽牌 | 订阅制 | 沉浸式体验 |
| Hall of Tarot | 完全免费、无需注册 | 免费 | 低门槛入口 |
| TarotQA | 问答式、新手友好 | 免费 | 详细牌义解释 |

### 2.2 行业趋势
1. **仪式感强化**：从纯文本升级到视觉化、互动式体验
2. **个性化解读**：AI根据用户问题生成千人千面的解读
3. **交互深化**：支持多轮对话、追问、上下文记忆
4. **心理学融合**：结合现代心理学视角，提供建设性建议

---

## 三、功能需求

### 3.1 MVP阶段功能（第一期）

#### 3.1.1 首页
- 神秘主题视觉设计（深紫+金色）
- 星空粒子流动背景
- 占卜入口卡片（单张牌、三张牌）
- 简介文案和引导

#### 3.1.2 牌阵选择页
- 牌阵类型展示
  - 单张牌（每日一卡/快速指引）
  - 三张牌（过去-现在-未来）
- 问题输入框（可选）
- 牌阵说明和适用场景

#### 3.1.3 占卜过程页
- **洗牌阶段**
  - 3D牌组洗牌动画（螺旋旋转）
  - 用户点击/长按触发洗牌
  - 洗牌音效（可选）

- **抽牌阶段**
  - 牌组扇形展开
  - 用户点击选择卡牌
  - 选中牌飞向目标位置

- **翻牌阶段**
  - 3D perspective 翻转动画
  - 正位/逆位随机确定
  - 牌面渐显特效

#### 3.1.4 解读结果页
- 牌面展示区
  - 抽取的牌面图片
  - 正位/逆位标识
  - 牌名和关键词

- AI解读区
  - 综合解读内容
  - 每张牌的单独解读
  - 牌与牌之间的关系分析
  - 建议和指引

- 操作区
  - 查看牌义详情
  - 重新占卜
  - 分享结果（生成图片）

### 3.2 后续迭代功能（第二期+）

#### 用户系统
- 注册/登录（手机号、微信）
- 个人中心
- 占卜历史记录
- 收藏功能

#### 高级牌阵
- 凯尔特十字（10张牌）
- 爱情专用牌阵
- 事业专用牌阵
- 二选一牌阵

#### 会员功能
- VIP会员订阅
- 无限占卜次数
- 高级牌阵解锁
- 去广告

#### 多端扩展
- 移动端H5
- 微信小程序
- iOS/Android App

---

## 四、技术架构

### 4.1 整体架构
```
┌─────────────────────────────────────────────────────────────┐
│                        客户端层                              │
├─────────────┬─────────────┬─────────────┬──────────────────┤
│   Web端     │   H5移动端   │  微信小程序  │   原生App        │
│  (Vue 3)    │  (Vue 3)    │  (uni-app)  │  (Flutter)       │
└─────────────┴─────────────┴─────────────┴──────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                        API网关层                             │
│                    (Nginx / Kong)                           │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                        服务层                                │
│                   (FastAPI Backend)                         │
├─────────────┬─────────────┬─────────────┬──────────────────┤
│  塔罗牌服务  │   占卜服务   │   AI服务    │   用户服务       │
│ Cards API   │ Reading API │ LLM Service │  User API        │
└─────────────┴─────────────┴─────────────┴──────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                        数据层                                │
├─────────────────────────┬───────────────────────────────────┤
│     PostgreSQL          │           Redis                   │
│   (持久化存储)           │        (缓存/会话)                │
└─────────────────────────┴───────────────────────────────────┘
```

### 4.2 前端技术栈

| 技术 | 版本 | 用途 |
|------|------|------|
| Vue | 3.4+ | 前端框架 |
| TypeScript | 5.0+ | 类型安全 |
| Vite | 5.0+ | 构建工具 |
| Vue Router | 4.x | 路由管理 |
| Pinia | 2.x | 状态管理 |
| GSAP | 3.x | 高级动画 |
| Three.js | r160+ | 3D效果 |
| Tailwind CSS | 3.x | 样式框架 |
| Axios | 1.x | HTTP请求 |

### 4.3 后端技术栈

| 技术 | 版本 | 用途 |
|------|------|------|
| Python | 3.11+ | 编程语言 |
| FastAPI | 0.109+ | Web框架 |
| SQLAlchemy | 2.0+ | ORM |
| Alembic | 1.13+ | 数据库迁移 |
| PostgreSQL | 16+ | 主数据库 |
| Redis | 7+ | 缓存 |
| Pydantic | 2.x | 数据验证 |
| uvicorn | 0.27+ | ASGI服务器 |
| OpenAI SDK | 1.x | AI集成 |

### 4.4 目录结构

```
TarotCards/
├── docs/                    # 文档目录
│   ├── requirements.md      # 需求文档
│   └── api.md              # API文档
│
├── backend/                 # 后端项目
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py         # FastAPI入口
│   │   ├── config.py       # 配置管理
│   │   ├── models/         # 数据模型
│   │   │   ├── __init__.py
│   │   │   ├── card.py
│   │   │   ├── spread.py
│   │   │   ├── reading.py
│   │   │   └── user.py
│   │   ├── schemas/        # Pydantic模型
│   │   │   ├── __init__.py
│   │   │   ├── card.py
│   │   │   ├── spread.py
│   │   │   └── reading.py
│   │   ├── api/            # API路由
│   │   │   ├── __init__.py
│   │   │   ├── cards.py
│   │   │   ├── spreads.py
│   │   │   └── readings.py
│   │   ├── services/       # 业务逻辑
│   │   │   ├── __init__.py
│   │   │   ├── card_service.py
│   │   │   ├── reading_service.py
│   │   │   └── ai_service.py
│   │   ├── db/             # 数据库
│   │   │   ├── __init__.py
│   │   │   ├── database.py
│   │   │   └── init_data.py
│   │   └── utils/          # 工具函数
│   │       ├── __init__.py
│   │       └── shuffle.py
│   ├── tests/              # 测试目录
│   ├── alembic/            # 数据库迁移
│   ├── requirements.txt
│   ├── .config.example
│   └── README.md
│
├── frontend/               # 前端项目
│   ├── src/
│   │   ├── main.ts
│   │   ├── App.vue
│   │   ├── assets/         # 静态资源
│   │   │   ├── images/
│   │   │   │   └── cards/  # 78张塔罗牌图片
│   │   │   └── styles/
│   │   ├── components/     # 组件
│   │   │   ├── common/     # 通用组件
│   │   │   ├── tarot/      # 塔罗相关组件
│   │   │   │   ├── TarotCard.vue
│   │   │   │   ├── CardDeck.vue
│   │   │   │   ├── ShuffleAnimation.vue
│   │   │   │   └── SpreadLayout.vue
│   │   │   └── layout/     # 布局组件
│   │   ├── views/          # 页面
│   │   │   ├── Home.vue
│   │   │   ├── SpreadSelect.vue
│   │   │   ├── Reading.vue
│   │   │   └── Result.vue
│   │   ├── stores/         # Pinia状态
│   │   │   ├── index.ts
│   │   │   └── reading.ts
│   │   ├── router/         # 路由配置
│   │   │   └── index.ts
│   │   ├── api/            # API请求
│   │   │   ├── index.ts
│   │   │   ├── cards.ts
│   │   │   └── readings.ts
│   │   ├── types/          # TypeScript类型
│   │   │   └── index.ts
│   │   └── utils/          # 工具函数
│   │       └── animation.ts
│   ├── public/
│   ├── index.html
│   ├── package.json
│   ├── vite.config.ts
│   ├── tailwind.config.js
│   └── tsconfig.json
│
└── README.md
```

---

## 五、API设计

### 5.1 塔罗牌API

#### GET /api/v1/cards
获取所有塔罗牌列表

**Response:**
```json
{
  "code": 0,
  "data": {
    "total": 78,
    "items": [
      {
        "id": 1,
        "code": "major_00",
        "name_cn": "愚者",
        "name_en": "The Fool",
        "arcana_type": "major",
        "number": 0,
        "image_url": "/images/cards/major_00.jpg",
        "keywords": ["新开始", "冒险", "纯真"]
      }
    ]
  }
}
```

#### GET /api/v1/cards/{card_id}
获取单张牌详情

**Response:**
```json
{
  "code": 0,
  "data": {
    "id": 1,
    "code": "major_00",
    "name_cn": "愚者",
    "name_en": "The Fool",
    "arcana_type": "major",
    "suit": null,
    "number": 0,
    "upright_meaning": {
      "general": "新的开始和冒险",
      "love": "新的感情关系",
      "career": "新的工作机会",
      "keywords": ["纯真", "信任", "自由"]
    },
    "reversed_meaning": {
      "general": "鲁莽和缺乏思考",
      "love": "感情的不稳定",
      "career": "职业的混乱",
      "keywords": ["冲动", "愚蠢", "冒失"]
    },
    "element": "风",
    "zodiac": null,
    "symbolism": "象征无限可能和勇敢踏出第一步",
    "image_url": "/images/cards/major_00.jpg"
  }
}
```

### 5.2 牌阵API

#### GET /api/v1/spreads
获取牌阵列表

**Response:**
```json
{
  "code": 0,
  "data": [
    {
      "id": 1,
      "name": "single",
      "display_name": "单张牌",
      "card_count": 1,
      "description": "快速获取每日指引",
      "difficulty": "easy",
      "best_for": ["日常指引", "是非题"]
    },
    {
      "id": 2,
      "name": "three_card",
      "display_name": "三张牌",
      "card_count": 3,
      "description": "过去-现在-未来",
      "difficulty": "easy",
      "best_for": ["时间线分析", "简单问题"]
    }
  ]
}
```

### 5.3 占卜API

#### POST /api/v1/readings
创建新的占卜

**Request:**
```json
{
  "spread_id": 2,
  "question": "我的事业前景如何？"
}
```

**Response:**
```json
{
  "code": 0,
  "data": {
    "id": "reading_uuid",
    "spread": {
      "name": "three_card",
      "display_name": "三张牌"
    },
    "question": "我的事业前景如何？",
    "cards": [
      {
        "position": 1,
        "position_meaning": "过去",
        "card": {
          "id": 1,
          "code": "major_00",
          "name_cn": "愚者",
          "image_url": "/images/cards/major_00.jpg"
        },
        "is_reversed": false
      },
      {
        "position": 2,
        "position_meaning": "现在",
        "card": {
          "id": 8,
          "code": "major_07",
          "name_cn": "战车",
          "image_url": "/images/cards/major_07.jpg"
        },
        "is_reversed": false
      },
      {
        "position": 3,
        "position_meaning": "未来",
        "card": {
          "id": 19,
          "code": "major_18",
          "name_cn": "太阳",
          "image_url": "/images/cards/major_18.jpg"
        },
        "is_reversed": false
      }
    ],
    "interpretation": {
      "summary": "您的事业正处于上升期...",
      "card_readings": [
        {
          "position": 1,
          "reading": "愚者出现在过去位置，表明您曾经勇敢地开始了新的旅程..."
        },
        {
          "position": 2,
          "reading": "战车在现在位置，说明您当前正在积极推进事业发展..."
        },
        {
          "position": 3,
          "reading": "太阳出现在未来位置，预示着光明和成功..."
        }
      ],
      "advice": "保持当前的积极态度，继续努力..."
    },
    "created_at": "2024-01-15T10:30:00Z"
  }
}
```

---

## 六、UI/UX设计规范

> 详细规范请参考: [UI风格指南](./ui-style-guide.md)

### 6.1 视觉风格

#### 色彩体系
```css
/* 主色调 */
--mystical-dark: #1a0a2e;       /* 深邃紫黑 - 主背景 */
--mystical-purple: #2d1b4e;     /* 暗紫色 - 卡片背景 */
--mystical-violet: #4a2c7a;     /* 中紫色 - 悬停/激活态 */

/* 强调色 - 金色系 */
--gold-primary: #d4af37;        /* 主金色 - CTA按钮 */
--gold-light: #f4e4bc;          /* 浅金色 - 文字高亮 */
--gold-dark: #b8860b;           /* 暗金色 - 渐变终点 */

/* 辅助色 */
--accent-teal: #70c1b3;         /* 青绿色 - 辅助点缀 */
--accent-rose: #c77dff;         /* 玫瑰紫 - 魔法粒子 */

/* 文字色 */
--text-primary: #ffffff;        /* 主要文字 */
--text-secondary: #b8b8c0;      /* 次要文字 */

/* 发光效果 */
--glow-gold: 0 0 20px rgba(212, 175, 55, 0.5),
             0 0 40px rgba(212, 175, 55, 0.3);
```

#### 字体规范
```css
/* 标题 - 衬线字体 */
--font-title: 'Cinzel', 'Noto Serif SC', serif;

/* 正文 - 无衬线字体 */
--font-body: 'Inter', 'Noto Sans SC', sans-serif;

/* 字号层级 */
H1: 48px / 3rem    /* 页面主标题 */
H2: 32px / 2rem    /* 区块标题 */
H3: 24px / 1.5rem  /* 卡片标题 */
Body: 16px / 1rem  /* 正文 */
Caption: 12px      /* 标注 */
```

### 6.2 动效规范

#### 洗牌动画 (重构后)
```javascript
// GSAP 时间线 - 大尺寸3D洗牌
const shuffleAnimation = {
  // 容器参数
  container: {
    width: '100%',
    height: '600px',      // 增大高度
    perspective: 1200     // 增强3D效果
  },

  // 螺旋旋转
  spiral: {
    duration: 1.5,
    rotations: 2,
    ease: 'power2.inOut'
  },

  // 卡牌散开
  scatter: {
    duration: 0.8,
    radius: 300,          // 散开半径增大
    maxRotation: 45,
    stagger: 0.02,
    ease: 'power3.out'
  },

  // 卡牌聚合
  gather: {
    duration: 0.6,
    ease: 'power3.in'
  }
};
```

#### 翻牌动画
```css
.tarot-card {
  perspective: 1000px;
  transform-style: preserve-3d;
}

.tarot-card-inner {
  transition: transform 0.8s cubic-bezier(0.175, 0.885, 0.32, 1.275);
  transform-style: preserve-3d;
}

.tarot-card.flipped .tarot-card-inner {
  transform: rotateY(180deg);
}

.tarot-card-front,
.tarot-card-back {
  backface-visibility: hidden;
}
```

#### 卡牌悬浮效果
```css
.tarot-card:hover {
  transform: translateY(-8px) scale(1.02);
  box-shadow: var(--glow-gold);
  transition: all 0.3s ease;
}
```

### 6.3 凯尔特十字3D空间布局

> **重要更新**: 解决位置1和位置2重叠的Bug，采用3D空间布局

```css
/* 3D 牌阵容器 */
.celtic-cross-3d {
  perspective: 1200px;
  transform-style: preserve-3d;
}

/* 十字部分 - 使用3D坐标避免重叠 */
.position-1 { /* 中心 - 当前境况 */
  transform: translate3d(-50%, -50%, 0);
}

.position-2 { /* 横跨 - 挑战 */
  /* Z轴抬高30px，避免与位置1重叠 */
  transform: translate3d(-50%, -50%, 30px) rotateZ(90deg);
}

.position-3 { /* 下方 - 潜意识 */
  transform: translate3d(-50%, 178px, -20px);
}

.position-4 { /* 上方 - 目标 */
  transform: translate3d(-50%, -278px, -20px);
}

.position-5 { /* 左侧 - 过去 */
  transform: translate3d(-248px, -50%, -30px);
}

.position-6 { /* 右侧 - 未来 */
  transform: translate3d(148px, -50%, -30px);
}

/* 权杖列 7-10 */
.staff-section {
  transform: translateZ(-10px);
}
```

**3D布局示意图**:
```
               Z轴 (深度)
                ↑
   位置4 (z:-20)  │
       ↓         │
  位置5 ←── 位置1 ──→ 位置6     权杖列
  (z:-30)   (z:0)   (z:-30)    ┌───┐
       ↑    位置2              │10 │ (结果)
       │   (z:+30)             ├───┤
   位置3 (z:-20)               │ 9 │ (希望/恐惧)
                               ├───┤
                               │ 8 │ (环境)
                               ├───┤
                               │ 7 │ (自我)
                               └───┘
```

### 6.4 响应式断点

```css
/* Mobile First */
--breakpoint-sm: 640px;   /* 大手机 */
--breakpoint-md: 768px;   /* 平板竖屏 */
--breakpoint-lg: 1024px;  /* 平板横屏 */
--breakpoint-xl: 1280px;  /* 小桌面 */
--breakpoint-2xl: 1536px; /* 大桌面 */

/* 卡牌尺寸响应式 */
移动端 (< 768px):  80px × 130px
平板 (768-1024px): 110px × 180px
桌面 (> 1024px):   128px × 208px
```

---

## 七、数据库设计

### 7.1 ER图

```
┌───────────────┐       ┌───────────────┐
│  tarot_cards  │       │    spreads    │
├───────────────┤       ├───────────────┤
│ id (PK)       │       │ id (PK)       │
│ code          │       │ name          │
│ name_cn       │       │ display_name  │
│ name_en       │       │ card_count    │
│ arcana_type   │       │ positions     │
│ suit          │       │ description   │
│ number        │       │ difficulty    │
│ upright_mean  │       │ best_for      │
│ reversed_mean │       │ created_at    │
│ element       │       └───────┬───────┘
│ zodiac        │               │
│ symbolism     │               │
│ image_url     │               │
│ created_at    │               │
└───────┬───────┘               │
        │                       │
        │   ┌───────────────────┘
        │   │
        ▼   ▼
┌───────────────────────────────┐
│           readings            │
├───────────────────────────────┤
│ id (PK)                       │
│ user_id (FK) - nullable       │
│ spread_id (FK)                │
│ question                      │
│ cards_drawn (JSONB)           │
│ interpretation (JSONB)        │
│ is_favorite                   │
│ created_at                    │
└───────────────────────────────┘
```

### 7.2 表结构详情

```sql
-- 塔罗牌表
CREATE TABLE tarot_cards (
    id SERIAL PRIMARY KEY,
    code VARCHAR(20) UNIQUE NOT NULL,
    name_cn VARCHAR(50) NOT NULL,
    name_en VARCHAR(50) NOT NULL,
    arcana_type VARCHAR(10) NOT NULL CHECK (arcana_type IN ('major', 'minor')),
    suit VARCHAR(20) CHECK (suit IN ('wands', 'cups', 'swords', 'pentacles')),
    number INTEGER NOT NULL,
    upright_meaning JSONB NOT NULL,
    reversed_meaning JSONB NOT NULL,
    element VARCHAR(10),
    zodiac VARCHAR(50),
    symbolism TEXT,
    image_url VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 牌阵表
CREATE TABLE spreads (
    id SERIAL PRIMARY KEY,
    name VARCHAR(50) UNIQUE NOT NULL,
    display_name VARCHAR(50) NOT NULL,
    card_count INTEGER NOT NULL,
    positions JSONB NOT NULL,
    description TEXT,
    difficulty VARCHAR(20) DEFAULT 'easy',
    best_for TEXT[],
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 占卜记录表
CREATE TABLE readings (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id INTEGER REFERENCES users(id) ON DELETE SET NULL,
    spread_id INTEGER REFERENCES spreads(id) NOT NULL,
    question TEXT,
    cards_drawn JSONB NOT NULL,
    interpretation JSONB,
    is_favorite BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 索引
CREATE INDEX idx_readings_user_id ON readings(user_id);
CREATE INDEX idx_readings_created_at ON readings(created_at DESC);
CREATE INDEX idx_tarot_cards_arcana ON tarot_cards(arcana_type);
```

---

## 八、78张塔罗牌数据

### 8.1 大阿卡纳（22张）

| 编号 | 代码 | 中文名 | 英文名 | 元素 |
|------|------|--------|--------|------|
| 0 | major_00 | 愚者 | The Fool | 风 |
| 1 | major_01 | 魔术师 | The Magician | 风 |
| 2 | major_02 | 女祭司 | The High Priestess | 水 |
| 3 | major_03 | 女皇 | The Empress | 土 |
| 4 | major_04 | 皇帝 | The Emperor | 火 |
| 5 | major_05 | 教皇 | The Hierophant | 土 |
| 6 | major_06 | 恋人 | The Lovers | 风 |
| 7 | major_07 | 战车 | The Chariot | 水 |
| 8 | major_08 | 力量 | Strength | 火 |
| 9 | major_09 | 隐者 | The Hermit | 土 |
| 10 | major_10 | 命运之轮 | Wheel of Fortune | 火 |
| 11 | major_11 | 正义 | Justice | 风 |
| 12 | major_12 | 倒吊人 | The Hanged Man | 水 |
| 13 | major_13 | 死神 | Death | 水 |
| 14 | major_14 | 节制 | Temperance | 火 |
| 15 | major_15 | 恶魔 | The Devil | 土 |
| 16 | major_16 | 塔 | The Tower | 火 |
| 17 | major_17 | 星星 | The Star | 风 |
| 18 | major_18 | 月亮 | The Moon | 水 |
| 19 | major_19 | 太阳 | The Sun | 火 |
| 20 | major_20 | 审判 | Judgement | 火 |
| 21 | major_21 | 世界 | The World | 土 |

### 8.2 小阿卡纳（56张）

#### 权杖牌组（14张）
| 代码 | 中文名 | 英文名 |
|------|--------|--------|
| wands_01 | 权杖王牌 | Ace of Wands |
| wands_02 | 权杖二 | Two of Wands |
| ... | ... | ... |
| wands_14 | 权杖国王 | King of Wands |

#### 圣杯牌组（14张）
| 代码 | 中文名 | 英文名 |
|------|--------|--------|
| cups_01 | 圣杯王牌 | Ace of Cups |
| ... | ... | ... |

#### 宝剑牌组（14张）
| 代码 | 中文名 | 英文名 |
|------|--------|--------|
| swords_01 | 宝剑王牌 | Ace of Swords |
| ... | ... | ... |

#### 星币牌组（14张）
| 代码 | 中文名 | 英文名 |
|------|--------|--------|
| pentacles_01 | 星币王牌 | Ace of Pentacles |
| ... | ... | ... |

---

## 九、开发计划

### 9.1 MVP阶段（第一期）

**后端开发任务**：
1. 项目初始化（FastAPI + 目录结构）
2. 数据库模型定义
3. 78张牌数据导入
4. 牌阵数据初始化
5. Cards API 实现
6. Spreads API 实现
7. Readings API 实现
8. AI解读服务集成
9. 单元测试

**前端开发任务**：
1. 项目初始化（Vue3 + Vite + TypeScript）
2. Tailwind CSS 主题配置
3. 基础布局组件
4. 首页开发（星空背景）
5. 牌阵选择页
6. TarotCard 组件（3D效果）
7. 洗牌动画组件
8. 翻牌动画组件
9. 占卜过程页
10. 解读结果页
11. API对接
12. 响应式适配

### 9.2 迭代计划

**第二期**：
- 用户注册/登录
- 占卜历史记录
- 凯尔特十字牌阵
- 追问机制

**第三期**：
- VIP会员系统
- 更多牌阵
- 分享功能优化
- 微信小程序

---

## 十、验收标准

### 10.1 功能验收
- [ ] 首页正常展示，星空背景流畅
- [ ] 可选择单张牌和三张牌占卜
- [ ] 洗牌3D动画流畅无卡顿
- [ ] 抽牌交互正常
- [ ] 翻牌3D动画效果正确
- [ ] AI解读内容合理、专业
- [ ] 牌义详情可正常查看
- [ ] 响应式在移动端正常显示

### 10.2 性能验收
- [ ] 首页加载时间 < 3秒
- [ ] 动画帧率 >= 30fps
- [ ] API响应时间 < 500ms（不含AI生成）
- [ ] AI生成时间 < 10秒

### 10.3 代码质量
- [ ] 前端代码通过ESLint检查
- [ ] 后端代码通过pytest测试
- [ ] 测试覆盖率 >= 80%
- [ ] 无严重安全漏洞

---

## 附录

### A. 参考资源

**竞品网站**：
- AI塔罗助手: https://tarot.yjyz.chat/
- Tarotap: https://tarotap.com/
- Quin: https://askquin.ai/
- Hall of Tarot: https://www.halloftarot.com/
- TarotQA: https://tarotqa.com/

**开源资源**：
- 塔罗牌API: https://github.com/LindseyB/tarot-api
- RWS牌组图片: Creative Commons 授权

**技术文档**：
- Vue 3: https://vuejs.org/
- FastAPI: https://fastapi.tiangolo.com/
- GSAP: https://greensock.com/gsap/
- Three.js: https://threejs.org/

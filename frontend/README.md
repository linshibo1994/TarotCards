# TarotCards Frontend

塔罗牌AI占卜平台 - 前端项目

## 技术栈

- **Vue 3.4+** - 渐进式JavaScript框架
- **TypeScript 5.3+** - 类型安全
- **Vite 5.0+** - 极速的前端构建工具
- **Vue Router 4.x** - 官方路由管理器
- **Pinia 2.x** - 新一代状态管理
- **Tailwind CSS 3.x** - 实用优先的CSS框架
- **GSAP 3.x** - 高性能动画库
- **Axios 1.x** - HTTP客户端

## 项目结构

```
frontend/
├── src/
│   ├── api/              # API请求层
│   │   ├── index.ts      # axios配置
│   │   ├── cards.ts      # 塔罗牌API
│   │   ├── spreads.ts    # 牌阵API
│   │   └── readings.ts   # 占卜API
│   ├── assets/           # 静态资源
│   │   └── styles/       # 样式文件
│   │       ├── main.css  # 主样式
│   │       └── tailwind.css # Tailwind入口
│   ├── components/       # 组件
│   │   ├── common/       # 通用组件
│   │   ├── layout/       # 布局组件
│   │   └── tarot/        # 塔罗牌相关组件
│   ├── router/           # 路由配置
│   │   └── index.ts
│   ├── stores/           # Pinia状态管理
│   │   ├── index.ts      # Pinia实例
│   │   └── reading.ts    # 占卜状态
│   ├── types/            # TypeScript类型定义
│   │   └── index.ts
│   ├── views/            # 页面组件
│   │   ├── Home.vue      # 首页
│   │   ├── SpreadSelect.vue # 牌阵选择
│   │   ├── Reading.vue   # 占卜过程
│   │   └── Result.vue    # 结果页
│   ├── App.vue           # 根组件
│   └── main.ts           # 入口文件
├── public/               # 公共资源
├── index.html            # HTML模板
├── package.json          # 项目依赖
├── vite.config.ts        # Vite配置
├── tsconfig.json         # TypeScript配置
├── tailwind.config.js    # Tailwind配置
├── postcss.config.js     # PostCSS配置
└── .config.example          # 环境变量示例
```

## 快速开始

### 1. 安装依赖

```bash
npm install
```

### 2. 配置环境变量

```bash
cp .config.example .config
```

编辑 `.config` 文件，配置后端API地址：

```env
VITE_API_BASE_URL=http://localhost:8000/api/v1
```

### 3. 启动开发服务器

```bash
npm run dev
```

访问 http://localhost:3000

### 4. 构建生产版本

```bash
npm run build
```

### 5. 预览生产构建

```bash
npm run preview
```

## 主要功能

### 已实现

- ✅ 项目基础架构
- ✅ 路由配置（首页、牌阵选择、占卜、结果）
- ✅ Pinia状态管理
- ✅ API请求层封装
- ✅ TypeScript类型定义
- ✅ Tailwind CSS神秘主题配置
- ✅ 基础页面布局

### 待开发

- ⏳ 星空粒子背景动画
- ⏳ 塔罗牌组件（3D效果）
- ⏳ 洗牌动画（GSAP）
- ⏳ 抽牌交互
- ⏳ 翻牌动画（3D perspective）
- ⏳ AI解读结果展示
- ⏳ 牌义详情弹窗
- ⏳ 分享功能

## 设计规范

### 色彩体系

```css
主色调：
- mystical-dark: #1a0a2e    (深紫色)
- mystical-purple: #2d1b4e  (紫色)
- mystical-blue: #0d1b2a    (深蓝色)

金色系：
- gold-primary: #d4af37     (金色)
- gold-light: #f4e4bc       (浅金色)
- gold-dark: #b8860b        (深金色)

文字色：
- text-primary: #f4e4bc     (主文字)
- text-secondary: #a89984   (副文字)
```

### 字体规范

```css
标题字体: 'Playfair Display', 'Noto Serif SC', serif
正文字体: 'Inter', 'Noto Sans SC', sans-serif
```

## API 接口

### 塔罗牌接口

- `GET /api/v1/cards` - 获取所有塔罗牌
- `GET /api/v1/cards/:id` - 获取单张牌详情

### 牌阵接口

- `GET /api/v1/spreads` - 获取所有牌阵
- `GET /api/v1/spreads/:name` - 获取牌阵详情

### 占卜接口

- `POST /api/v1/readings` - 创建占卜
- `GET /api/v1/readings/:id` - 获取占卜结果

## 开发规范

### 组件命名

- 使用 PascalCase（大驼峰）
- 多词组件名（避免与HTML标签冲突）
- 例如：`TarotCard.vue`, `CardDeck.vue`

### 样式规范

- 优先使用 Tailwind CSS 工具类
- 复杂样式使用 scoped style
- 动画优先使用 GSAP

### 类型定义

- 所有 API 响应定义类型
- 组件 props 使用 TypeScript 类型
- 避免使用 `any` 类型

## 性能优化

- 路由懒加载
- 图片懒加载
- 代码分割
- Tree shaking
- 资源压缩

## 浏览器支持

- Chrome >= 90
- Firefox >= 88
- Safari >= 14
- Edge >= 90

## 许可证

MIT

## 联系方式

如有问题，请提交 Issue 或 Pull Request。

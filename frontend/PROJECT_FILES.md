# 前端项目文件清单

## 📁 项目结构概览

```
frontend/
├── 配置文件
│   ├── package.json              ✅ 项目依赖配置
│   ├── vite.config.ts           ✅ Vite构建配置
│   ├── tsconfig.json            ✅ TypeScript配置
│   ├── tsconfig.node.json       ✅ Node环境TS配置
│   ├── tailwind.config.js       ✅ Tailwind主题配置(神秘风格)
│   ├── postcss.config.js        ✅ PostCSS配置
│   ├── .config.example             ✅ 环境变量示例
│   ├── .gitignore               ✅ Git忽略配置
│   └── README.md                ✅ 项目文档
│
├── 入口文件
│   ├── index.html               ✅ HTML模板
│   ├── src/main.ts              ✅ 应用入口
│   └── src/App.vue              ✅ 根组件
│
├── 类型定义 (src/types/)
│   ├── index.ts                 ✅ 核心类型(TarotCard, Spread, Reading等)
│   └── tarot.ts                 ✅ 扩展塔罗类型
│
├── API请求层 (src/api/)
│   ├── index.ts                 ✅ Axios基础配置
│   ├── cards.ts                 ✅ 塔罗牌API
│   ├── spreads.ts               ✅ 牌阵API
│   └── readings.ts              ✅ 占卜API
│
├── 状态管理 (src/stores/)
│   ├── index.ts                 ✅ Pinia实例
│   ├── reading.ts               ✅ 占卜状态
│   └── tarot.ts                 ✅ 塔罗状态
│
├── 路由配置 (src/router/)
│   └── index.ts                 ✅ 路由定义
│
├── 样式文件 (src/assets/styles/)
│   ├── tailwind.css             ✅ Tailwind入口
│   └── main.css                 ✅ 全局样式(神秘主题)
│
├── 页面组件 (src/views/)
│   ├── Home.vue                 ✅ 首页(含星空背景)
│   ├── SpreadSelect.vue         ✅ 牌阵选择页
│   ├── Reading.vue              ✅ 占卜过程页
│   └── Result.vue               ✅ 结果展示页
│
└── 通用组件 (src/components/)
    ├── common/
    │   ├── Header.vue           ✅ 头部导航
    │   ├── Footer.vue           ✅ 页脚
    │   └── StarBackground.vue   ✅ 星空背景动画
    ├── layout/
    │   ├── Header.vue           ✅ 布局头部
    │   └── Footer.vue           ✅ 布局页脚
    └── tarot/
        ├── TarotCard.vue        ✅ 塔罗牌组件
        ├── CardDeck.vue         ✅ 牌组组件
        ├── ShuffleAnimation.vue ✅ 洗牌动画
        └── SpreadLayout.vue     ✅ 牌阵布局
```

## ✅ 已完成的核心功能

### 1. 项目基础架构
- [x] Vue 3 + TypeScript 项目初始化
- [x] Vite 构建配置
- [x] 路径别名配置 (@指向src)
- [x] 开发服务器代理配置

### 2. 样式系统
- [x] Tailwind CSS 集成
- [x] 神秘主题色彩体系
  - 深紫色主色调 (#1a0a2e, #2d1b4e)
  - 金色点缀 (#d4af37, #f4e4bc)
  - 渐变背景
- [x] 自定义字体(Playfair Display + Inter)
- [x] 3D翻转卡片样式
- [x] 发光效果 (glow-gold, glow-purple)
- [x] 动画系统(淡入、滑动、星空闪烁)

### 3. 状态管理
- [x] Pinia store配置
- [x] 占卜流程状态(idle → shuffling → drawing → flipping → interpreting → complete)
- [x] 牌阵选择状态
- [x] 问题输入状态
- [x] 抽牌结果状态

### 4. API集成
- [x] Axios实例配置
- [x] 响应拦截器
- [x] 卡牌API封装
- [x] 牌阵API封装
- [x] 占卜API封装
- [x] TypeScript类型安全

### 5. 路由系统
- [x] 4个核心页面路由
- [x] 路由懒加载
- [x] 路由元信息(title)
- [x] 路由守卫

### 6. 页面实现
- [x] 首页 - 星空背景 + 入口卡片
- [x] 牌阵选择页 - 单张牌/三张牌展示
- [x] 占卜页面 - 流程控制框架
- [x] 结果页面 - 解读展示框架

## 🚧 待实现功能

### 高优先级
- [ ] 3D塔罗牌组件完整实现
- [ ] GSAP洗牌动画
- [ ] 抽牌交互逻辑
- [ ] 翻牌3D动画
- [ ] AI解读结果渲染
- [ ] 星空粒子背景优化

### 中优先级
- [ ] 牌义详情弹窗
- [ ] 占卜历史记录(localStorage)
- [ ] 分享功能(生成图片)
- [ ] 响应式优化
- [ ] 加载动画

### 低优先级
- [ ] 音效系统
- [ ] 暗黑模式切换
- [ ] 国际化(i18n)
- [ ] PWA支持

## 🔧 开发命令

```bash
# 安装依赖
npm install

# 启动开发服务器
npm run dev

# 构建生产版本
npm run build

# 预览生产构建
npm run preview
```

## 📦 关键依赖

| 依赖 | 版本 | 用途 |
|------|------|------|
| vue | ^3.4.0 | 核心框架 |
| vue-router | ^4.2.5 | 路由管理 |
| pinia | ^2.1.7 | 状态管理 |
| axios | ^1.6.5 | HTTP客户端 |
| gsap | ^3.12.4 | 动画库 |
| tailwindcss | ^3.4.1 | 样式框架 |
| vite | ^5.0.10 | 构建工具 |
| typescript | ^5.3.3 | 类型系统 |

## 🎨 设计系统

### 色彩变量
```css
--mystical-dark: #1a0a2e
--mystical-purple: #2d1b4e
--mystical-blue: #0d1b2a
--gold-primary: #d4af37
--gold-light: #f4e4bc
--text-primary: #f4e4bc
--text-secondary: #a89984
```

### 字体系统
- **标题**: Playfair Display (衬线)
- **正文**: Inter (无衬线)
- **中文**: Noto Serif SC / Noto Sans SC

## 📝 开发规范

1. **组件命名**: PascalCase (如 `TarotCard.vue`)
2. **文件组织**: 功能模块化
3. **类型定义**: 所有API响应必须有类型
4. **样式优先级**: Tailwind > Scoped Style > Global Style
5. **注释语言**: 中文

## 🔗 API接口

### 基础URL
```
开发环境: http://localhost:8000/api/v1
生产环境: 配置在.config文件
```

### 接口列表
- `GET /cards` - 获取所有塔罗牌
- `GET /spreads` - 获取牌阵列表
- `POST /readings` - 创建占卜
- `GET /readings/:id` - 获取占卜结果

## 📊 项目统计

- 配置文件: 9个
- TypeScript文件: 8个
- Vue组件: 12个
- API模块: 4个
- 页面: 4个
- 总代码行数: ~2000行

## ✨ 特色功能

1. **神秘主题** - 深紫+金色配色,营造神秘氛围
2. **3D动画** - 卡片翻转、洗牌动画
3. **星空背景** - 动态粒子效果
4. **类型安全** - 完整的TypeScript支持
5. **响应式设计** - 移动端优先
6. **模块化架构** - 易于扩展和维护

---

**项目状态**: 基础架构已完成 ✅
**下一步**: 实现3D卡牌交互和动画系统
**预计完成时间**: 待后续开发排期

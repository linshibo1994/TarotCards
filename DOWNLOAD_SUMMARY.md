# 塔罗牌图片下载项目总结

## 任务完成状态

已成功下载全部 78 张 Rider-Waite-Smith (RWS) 塔罗牌图片，并创建了牌背占位图片。

## 文件统计

### 图片文件（共 79 张）
- **大阿卡纳**: 22 张 (major_00.jpg ~ major_21.jpg)
- **权杖牌组**: 14 张 (wands_01.jpg ~ wands_14.jpg)
- **圣杯牌组**: 14 张 (cups_01.jpg ~ cups_14.jpg)
- **宝剑牌组**: 14 张 (swords_01.jpg ~ swords_14.jpg)
- **星币牌组**: 14 张 (pentacles_01.jpg ~ pentacles_14.jpg)
- **牌背图片**: 1 张 (card_back.jpg - 程序生成的占位图片)

### 工具脚本（根目录）
1. **download_cards.py** - 自动下载脚本
   - 从 GitHub 开源项目下载 RWS 塔罗牌图片
   - 支持断点续传（跳过已存在的文件）
   - 包含重试机制和礼貌延迟

2. **create_card_back.py** - 牌背生成脚本
   - 使用 PIL/Pillow 创建深蓝色牌背占位图片
   - 包含装饰性边框和星星图案
   - 尺寸: 280x480 像素

### 文档文件
1. **frontend/public/images/cards/README.md**
   - 图片来源和许可说明
   - 文件命名规范
   - 小阿卡纳编号说明
   - 参考资源链接

2. **frontend/public/images/cards/CARD_BACK_INFO.md**
   - 牌背图片使用说明
   - 推荐的牌背图片来源
   - 替换步骤指南

## 图片来源

### 主要来源
- **项目**: https://github.com/wicker/Rider-Waite-Reader
- **许可**: Public Domain (公共领域)
- **艺术家**: Pamela Colman Smith (1909)

### 版权说明
原始的 Rider-Waite-Smith 塔罗牌已进入公共领域，可以自由使用于个人和商业项目。

## 小阿卡纳编号系统

```
01 = Ace (王牌)
02-10 = 数字牌 2-10
11 = Page (侍从)
12 = Knight (骑士)
13 = Queen (皇后)
14 = King (国王)
```

## 使用建议

### 1. 图片路径
所有图片位于: `/frontend/public/images/cards/`

在前端代码中可以这样引用:
```javascript
// 大阿卡纳
const majorCard = `/images/cards/major_00.jpg`

// 小阿卡纳
const minorCard = `/images/cards/wands_01.jpg`

// 牌背
const cardBack = `/images/cards/card_back.jpg`
```

### 2. 牌背图片优化
当前的 `card_back.jpg` 是程序生成的简单占位图片。如需更专业的牌背，建议从以下来源获取：
- itch.io CC0 资源包: https://luciellaes.itch.io/rider-waite-smith-tarot-cards-cc0
- Wikimedia Commons 塔罗牌背类别

### 3. 重新下载
如需重新下载图片，运行:
```bash
python3 download_cards.py
```

脚本会自动跳过已存在的文件，只下载缺失的图片。

## 参考资源

- **Rider-Waite-Reader 项目**: https://github.com/wicker/Rider-Waite-Reader
- **Wikimedia Commons**: https://commons.wikimedia.org/wiki/Category:Rider-Waite_tarot_deck
- **Sacred Texts Archive**: https://sacred-texts.com/tarot/
- **CC0 塔罗牌资源**: https://luciellaes.itch.io/rider-waite-smith-tarot-cards-cc0

## 技术细节

### 图片规格
- **格式**: JPEG
- **平均尺寸**: 约 280x480 像素
- **文件大小**: 19KB - 90KB 不等
- **总大小**: 约 2.6 MB

### 下载时间
在正常网络条件下，完整下载 78 张图片约需 1-2 分钟。

## 已知限制

1. **牌背图片**: 原始仓库未提供牌背，当前使用程序生成的占位图片
2. **图片质量**: 图片为压缩的 JPEG 格式，适合网页展示但不适合高清打印
3. **颜色版本**: 使用的是彩色版本，如需黑白版本需要额外处理

## 完成日期

2025-12-12

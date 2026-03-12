/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{vue,js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      // 颜色系统
      colors: {
        // 核心品牌色 - 神秘紫
        'mystical': {
          'dark': '#1a0a2e',      // 深邃紫黑 - 主背景
          'purple': '#2d1b4e',    // 暗紫色 - 卡片背景
          'violet': '#4a2c7a',    // 中紫色 - 悬停/激活态
          'blue': '#0d1b2a',      // 保留原有的蓝色
        },
        // 强调色 - 金色系
        'gold': {
          'primary': '#d4af37',   // 主金色 - CTA按钮、重要元素
          'light': '#f4e4bc',     // 浅金色 - 文字高亮、边框
          'dark': '#b8860b',      // 暗金色 - 渐变终点
        },
        // 辅助色
        'accent': {
          'teal': '#70c1b3',      // 青绿色 - 辅助点缀
          'rose': '#c77dff',      // 玫瑰紫 - 魔法粒子
          'blue': '#4a90d9',      // 星空蓝 - 背景星星
        },
        // 文字色
        'text': {
          'primary': '#ffffff',   // 主要文字
          'secondary': '#b8b8c0', // 次要文字
          'tertiary': '#6b6b78',  // 辅助文字
        },
      },

      // 字体系统
      fontFamily: {
        'title': ['Cinzel', 'Noto Serif SC', 'serif'],                // 标题字体 - 优雅衬线
        'body': ['Inter', 'Noto Sans SC', 'sans-serif'],              // 正文字体 - 现代无衬线
        'mystical': ['Marcellus', 'Noto Serif SC', 'serif'],          // 装饰字体 - 神秘风格
        'mono': ['JetBrains Mono', 'Noto Sans SC', 'monospace'],      // 等宽字体 - 数字/代码
      },

      // 背景渐变
      backgroundImage: {
        // 主背景渐变 - 星空效果
        'mystical-gradient': 'radial-gradient(ellipse at center, #2d1b4e 0%, #1a0a2e 70%, #0a0014 100%)',
        // 金色按钮渐变
        'gold-gradient': 'linear-gradient(135deg, #d4af37 0%, #f4e4bc 50%, #d4af37 100%)',
        // 卡片背面渐变
        'card-back-gradient': 'linear-gradient(135deg, #2d1b4e 0%, #1a0a2e 100%)',
      },

      // 阴影系统
      boxShadow: {
        // 金色发光
        'glow-gold': '0 0 20px rgba(212, 175, 55, 0.5), 0 0 40px rgba(212, 175, 55, 0.3)',
        // 紫色发光
        'glow-purple': '0 0 20px rgba(199, 125, 255, 0.5)',
        // 卡片阴影
        'card': '0 4px 8px rgba(0, 0, 0, 0.3), 0 0 20px rgba(212, 175, 55, 0.1)',
        'card-hover': '0 12px 24px rgba(0, 0, 0, 0.4), 0 0 20px rgba(212, 175, 55, 0.5), 0 0 40px rgba(212, 175, 55, 0.3)',
      },

      // 动画系统
      animation: {
        'fade-in-up': 'fadeInUp 0.8s ease-out forwards',
        'pulse-glow': 'pulse-glow 2s ease-in-out infinite',
        'float': 'float 4s ease-in-out infinite',
        'twinkle': 'twinkle 3s ease-in-out infinite',
      },

      // 关键帧
      keyframes: {
        // 淡入上升
        fadeInUp: {
          'from': {
            opacity: '0',
            transform: 'translateY(30px)',
          },
          'to': {
            opacity: '1',
            transform: 'translateY(0)',
          },
        },
        // 脉冲发光
        'pulse-glow': {
          '0%, 100%': {
            boxShadow: '0 0 20px rgba(212, 175, 55, 0.3)',
          },
          '50%': {
            boxShadow: '0 0 40px rgba(212, 175, 55, 0.6)',
          },
        },
        // 漂浮效果
        float: {
          '0%, 100%': {
            transform: 'translateY(0)',
          },
          '50%': {
            transform: 'translateY(-10px)',
          },
        },
        // 星星闪烁
        twinkle: {
          '0%, 100%': {
            opacity: '0.3',
            transform: 'scale(1)',
          },
          '50%': {
            opacity: '1',
            transform: 'scale(1.2)',
          },
        },
      },

      // 间距扩展（8px 基础单位）
      spacing: {
        '1': '4px',
        '2': '8px',
        '3': '12px',
        '4': '16px',
        '5': '24px',
        '6': '32px',
        '8': '48px',
        '10': '64px',
        '12': '96px',
      },

      // 屏幕断点（确保包含所有标准断点）
      screens: {
        'sm': '640px',   // 大手机
        'md': '768px',   // 平板竖屏
        'lg': '1024px',  // 平板横屏
        'xl': '1280px',  // 小桌面
        '2xl': '1536px', // 大桌面
      },
    },
  },
  plugins: [],
}

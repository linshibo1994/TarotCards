import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'
import { fileURLToPath, URL } from 'node:url'

// https://vitejs.dev/config/
export default defineConfig({
  plugins: [vue()],
  resolve: {
    alias: {
      '@': fileURLToPath(new URL('./src', import.meta.url))
    }
  },
  server: {
    port: 3100,
    host: true,
    proxy: {
      '/api': {
        target: 'http://localhost:7100',
        changeOrigin: true
      }
    }
  },
  build: {
    outDir: 'dist',
    sourcemap: false,
    // 使用默认的 esbuild 压缩，移除 console 和 debugger
    minify: 'esbuild',
    esbuild: {
      drop: ['console', 'debugger']
    }
  }
})

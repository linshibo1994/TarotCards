"""
Gunicorn 生产环境配置
"""
import multiprocessing

# 绑定地址和端口
bind = "0.0.0.0:7100"

# 工作进程数
workers = multiprocessing.cpu_count() * 2 + 1

# 工作模式
worker_class = "uvicorn.workers.UvicornWorker"

# 超时设置
timeout = 120
keepalive = 5

# 日志
accesslog = "-"
errorlog = "-"
loglevel = "info"

# 进程名
proc_name = "tarot-backend"

# 优雅重启
graceful_timeout = 30
max_requests = 1000
max_requests_jitter = 50

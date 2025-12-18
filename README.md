# 🎬 影片风格分析与自动剪辑系统

一个基于 AI 的网页版视频风格分析与自动剪辑平台。

## ✨ 功能特性

- 📹 上传最多 3 个参考影片进行风格分析
- 🎨 自动分析影片风格特征（剪辑节奏、色彩风格、背景音乐等）
- 🤖 基于 DeepSeek / DouBao API 进行智能分析
- ✂️ 根据参考风格自动剪辑用户影片
- 📊 风格可视化展示（雷达图/图表）
- 🎵 可选自动配乐功能

## 🏗️ 技术架构

### 后端
- **框架**: FastAPI (Python)
- **数据库**: PostgreSQL
- **视频处理**: FFmpeg
- **存储**: 本地存储 / AWS S3
- **认证**: JWT

### 前端
- **框架**: Next.js 14 (App Router)
- **UI**: Tailwind CSS
- **状态管理**: Zustand
- **视频播放**: Video.js

## 🚀 快速开始

### 环境要求

- Python 3.10+
- Node.js 18+
- FFmpeg
- PostgreSQL

### 后端启动

```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
# 编辑 .env 配置数据库和 API 密钥
uvicorn app.main:app --reload
```

### 前端启动

```bash
cd frontend
npm install
cp .env.example .env.local
npm run dev
```

## 📁 项目结构

```
video-style-editor/
├── backend/                 # FastAPI 后端
│   ├── app/
│   │   ├── main.py         # 应用入口
│   │   ├── config.py       # 配置管理
│   │   ├── database.py     # 数据库连接
│   │   ├── models/         # 数据库模型
│   │   ├── schemas/        # Pydantic 模式
│   │   ├── routers/        # API 路由
│   │   ├── services/       # 业务逻辑
│   │   └── utils/          # 工具函数
│   ├── requirements.txt
│   └── .env.example
├── frontend/                # Next.js 前端
│   ├── app/                # 页面路由
│   ├── components/         # React 组件
│   ├── lib/                # 工具库
│   └── package.json
└── README.md
```

## 📡 API 端点

| 方法 | 端点 | 描述 |
|------|------|------|
| POST | /api/auth/register | 用户注册 |
| POST | /api/auth/login | 用户登录 |
| POST | /api/videos/upload | 上传视频 |
| POST | /api/analysis/analyze | 分析视频风格 |
| POST | /api/style/model | 生成风格模型 |
| POST | /api/edit/auto | 自动剪辑 |
| GET | /api/edit/download/{id} | 下载结果 |

## 📝 License

MIT License


# Travel Agent System

一个基于Google ADK (Agent Development Kit) 和A2A (Agent-to-Agent) 协议的智能旅行代理系统，提供前后端分离的现代化架构。

## 🚀 项目概述

本项目实现了一个智能旅行代理系统，能够：
- 通过自然语言交互理解用户旅行需求
- 利用Google ADK进行智能对话和任务规划
- 通过A2A协议与其他服务代理进行协作
- 提供完整的旅行规划、预订和管理功能

## 🏗️ 技术架构

### 后端技术栈
- **FastAPI**: 高性能Python Web框架
- **Google ADK**: Google Agent Development Kit，用于智能代理开发
- **A2A Protocol**: Agent-to-Agent通信协议
- **PostgreSQL**: 主数据库
- **Redis**: 缓存和会话存储
- **Docker**: 容器化部署

### 前端技术栈
- **React 18**: 现代化前端框架
- **TypeScript**: 类型安全的JavaScript
- **Tailwind CSS**: 实用优先的CSS框架
- **React Query**: 数据获取和状态管理
- **React Router**: 客户端路由
- **Vite**: 快速构建工具

## 📁 项目结构

```
travel-agent/
├── backend/                 # 后端服务
│   ├── app/
│   │   ├── api/            # API路由
│   │   ├── core/           # 核心配置
│   │   ├── models/         # 数据模型
│   │   ├── services/       # 业务逻辑
│   │   ├── agents/         # ADK代理实现
│   │   └── utils/          # 工具函数
│   ├── requirements.txt    # Python依赖
│   └── Dockerfile         # 后端容器配置
├── frontend/               # 前端应用
│   ├── src/
│   │   ├── components/     # React组件
│   │   ├── pages/          # 页面组件
│   │   ├── hooks/          # 自定义Hooks
│   │   ├── services/       # API服务
│   │   ├── types/          # TypeScript类型
│   │   └── utils/          # 工具函数
│   ├── package.json        # 前端依赖
│   └── Dockerfile         # 前端容器配置
├── docker-compose.yml      # 容器编排
├── .env.example           # 环境变量示例
└── README.md              # 项目文档
```

## 🔧 核心功能

### 智能对话系统
- 基于Google ADK的自然语言理解
- 多轮对话上下文管理
- 意图识别和实体提取

### A2A协议集成
- 与其他旅行服务代理通信
- 航班、酒店、租车服务集成
- 实时数据同步和状态管理

### 旅行规划功能
- 智能行程规划
- 多目的地旅行支持
- 预算优化建议
- 个性化推荐

### 预订管理
- 实时价格比较
- 预订状态跟踪
- 变更和取消管理
- 支付集成

## 🚀 快速开始

### 环境要求
- Python 3.9+
- Node.js 18+
- Docker & Docker Compose
- PostgreSQL 14+
- Redis 6+

### 安装步骤

1. **克隆项目**
```bash
git clone <repository-url>
cd travel-agent
```

2. **环境配置**
```bash
cp .env.example .env
# 编辑 .env 文件，配置必要的环境变量
```

3. **使用Docker启动服务**
```bash
docker-compose up -d
```

4. **手动启动（开发模式）**

**启动后端：**
```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

**启动前端：**
```bash
cd frontend
npm install
npm run dev
```

### 访问应用
- 前端应用: http://localhost:3000
- 后端API: http://localhost:8000
- API文档: http://localhost:8000/docs

## 🔑 环境变量配置

### 后端环境变量
```env
# 数据库配置
DATABASE_URL=postgresql://user:password@localhost:5432/travel_agent
REDIS_URL=redis://localhost:6379

# Google ADK配置
GOOGLE_ADK_API_KEY=your_google_adk_api_key
GOOGLE_ADK_PROJECT_ID=your_project_id

# A2A协议配置
A2A_BROKER_URL=your_a2a_broker_url
A2A_AGENT_ID=your_agent_id
A2A_SECRET_KEY=your_secret_key

# 第三方服务API
FLIGHT_API_KEY=your_flight_api_key
HOTEL_API_KEY=your_hotel_api_key
WEATHER_API_KEY=your_weather_api_key
```

### 前端环境变量
```env
VITE_API_BASE_URL=http://localhost:8000
VITE_GOOGLE_MAPS_API_KEY=your_google_maps_api_key
```

## 📚 API文档

### 核心API端点

#### 对话管理
- `POST /api/chat/message` - 发送消息给智能代理
- `GET /api/chat/history` - 获取对话历史
- `DELETE /api/chat/session` - 清除对话会话

#### 旅行规划
- `POST /api/travel/plan` - 创建旅行计划
- `GET /api/travel/plans` - 获取用户旅行计划
- `PUT /api/travel/plans/{plan_id}` - 更新旅行计划
- `DELETE /api/travel/plans/{plan_id}` - 删除旅行计划

#### 预订管理
- `POST /api/booking/flight` - 预订航班
- `POST /api/booking/hotel` - 预订酒店
- `GET /api/booking/status/{booking_id}` - 查询预订状态
- `PUT /api/booking/cancel/{booking_id}` - 取消预订

## 🔄 A2A协议集成

### 代理通信流程
1. **服务发现**: 通过A2A broker发现可用的旅行服务代理
2. **能力协商**: 与目标代理协商服务能力和接口
3. **任务委托**: 将特定任务委托给专业代理
4. **结果聚合**: 收集各代理的执行结果
5. **状态同步**: 实时同步任务执行状态

### 支持的服务代理
- **航班代理**: 处理航班搜索、预订、变更
- **酒店代理**: 处理酒店搜索、预订、评价
- **租车代理**: 处理租车服务、保险、取还车
- **天气代理**: 提供目的地天气信息
- **景点代理**: 推荐景点、门票、导览服务

## 🧪 测试

### 后端测试
```bash
cd backend
pytest tests/ -v
```

### 前端测试
```bash
cd frontend
npm test
```

### 集成测试
```bash
docker-compose -f docker-compose.test.yml up --abort-on-container-exit
```

## 📦 部署

### 生产环境部署
```bash
# 构建生产镜像
docker-compose -f docker-compose.prod.yml build

# 启动生产服务
docker-compose -f docker-compose.prod.yml up -d
```

### 环境配置
- 确保所有环境变量正确配置
- 配置SSL证书和HTTPS
- 设置数据库备份策略
- 配置监控和日志收集

## 🤝 贡献指南

1. Fork 项目
2. 创建功能分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 打开 Pull Request

## 📄 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情。

## 🆘 支持

如有问题或建议，请：
- 提交 [Issue](https://github.com/your-repo/issues)
- 发送邮件至 support@travel-agent.com
- 查看 [Wiki](https://github.com/your-repo/wiki) 获取更多文档

## 🔮 路线图

- [ ] 移动端应用开发
- [ ] 多语言支持
- [ ] 高级AI推荐算法
- [ ] 区块链支付集成
- [ ] VR/AR旅行预览
- [ ] 社交旅行功能

---

**注意**: 本项目需要有效的Google ADK API密钥和A2A协议访问权限。请确保在开始开发前获得相应的访问权限。

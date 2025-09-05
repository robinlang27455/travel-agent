# 开发指南

## 开发环境设置

### 前置要求

- Python 3.9+
- Node.js 18+
- Docker & Docker Compose
- PostgreSQL 14+
- Redis 6+

### 快速开始

1. **克隆项目**
```bash
git clone <repository-url>
cd travel-agent
```

2. **环境配置**
```bash
cp env.example .env
# 编辑 .env 文件，配置必要的环境变量
```

3. **使用Docker启动（推荐）**
```bash
./deploy.sh dev
```

4. **手动启动**

**启动后端：**
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

**启动前端：**
```bash
cd frontend
npm install
npm run dev
```

## 项目结构

```
travel-agent/
├── backend/                 # FastAPI后端
│   ├── app/
│   │   ├── api/            # API路由
│   │   ├── core/           # 核心配置
│   │   ├── models/         # 数据模型
│   │   ├── services/       # 业务逻辑
│   │   ├── agents/         # ADK代理实现
│   │   └── utils/          # 工具函数
│   ├── tests/              # 测试文件
│   └── requirements.txt    # Python依赖
├── frontend/               # React前端
│   ├── src/
│   │   ├── components/     # React组件
│   │   ├── pages/          # 页面组件
│   │   ├── services/       # API服务
│   │   ├── types/          # TypeScript类型
│   │   └── utils/          # 工具函数
│   └── package.json        # 前端依赖
└── docker-compose.yml      # 容器编排
```

## 开发工作流

### 后端开发

1. **创建新的API端点**
```python
# 在 app/api/api_v1/endpoints/ 中创建新文件
from fastapi import APIRouter
from app.services.your_service import YourService

router = APIRouter()

@router.get("/your-endpoint")
async def your_endpoint():
    return {"message": "Hello World"}
```

2. **添加数据模型**
```python
# 在 app/models/ 中创建新模型
from sqlalchemy import Column, String, DateTime
from app.core.database import Base

class YourModel(Base):
    __tablename__ = "your_table"
    
    id = Column(String, primary_key=True)
    name = Column(String, nullable=False)
```

3. **创建服务层**
```python
# 在 app/services/ 中创建服务
from sqlalchemy.ext.asyncio import AsyncSession

class YourService:
    def __init__(self, db: AsyncSession):
        self.db = db
    
    async def your_method(self):
        # 业务逻辑
        pass
```

### 前端开发

1. **创建新页面**
```typescript
// 在 src/pages/ 中创建新页面
import { Helmet } from 'react-helmet-async'

const YourPage = () => {
  return (
    <>
      <Helmet>
        <title>Your Page - Travel Agent</title>
      </Helmet>
      <div>Your page content</div>
    </>
  )
}

export default YourPage
```

2. **创建新组件**
```typescript
// 在 src/components/ 中创建组件
interface YourComponentProps {
  title: string
  onAction: () => void
}

const YourComponent = ({ title, onAction }: YourComponentProps) => {
  return (
    <div>
      <h2>{title}</h2>
      <button onClick={onAction}>Action</button>
    </div>
  )
}

export default YourComponent
```

3. **添加API服务**
```typescript
// 在 src/services/ 中添加API调用
import { apiClient } from './api'

export const yourService = {
  getData: async (): Promise<YourType[]> => {
    return apiClient.get<YourType[]>('/your-endpoint')
  },
  
  createData: async (data: CreateDataRequest): Promise<YourType> => {
    return apiClient.post<YourType>('/your-endpoint', data)
  }
}
```

## 测试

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

## 代码规范

### Python代码规范
- 使用Black进行代码格式化
- 使用isort进行导入排序
- 使用flake8进行代码检查
- 使用mypy进行类型检查

```bash
# 格式化代码
black app/
isort app/

# 代码检查
flake8 app/
mypy app/
```

### TypeScript代码规范
- 使用ESLint进行代码检查
- 使用Prettier进行代码格式化
- 遵循React最佳实践

```bash
# 代码检查
npm run lint

# 自动修复
npm run lint:fix

# 类型检查
npm run type-check
```

## 数据库管理

### 创建迁移
```bash
cd backend
alembic revision --autogenerate -m "描述你的更改"
```

### 应用迁移
```bash
alembic upgrade head
```

### 回滚迁移
```bash
alembic downgrade -1
```

## 调试

### 后端调试
```bash
# 使用调试模式启动
uvicorn app.main:app --reload --log-level debug

# 使用pdb调试
import pdb; pdb.set_trace()
```

### 前端调试
```bash
# 启动开发服务器
npm run dev

# 使用React DevTools
# 安装浏览器扩展进行调试
```

## 性能优化

### 后端优化
- 使用数据库连接池
- 实现缓存策略
- 优化SQL查询
- 使用异步处理

### 前端优化
- 代码分割和懒加载
- 图片优化
- 缓存策略
- 虚拟滚动

## 部署

### 开发环境
```bash
./deploy.sh dev
```

### 生产环境
```bash
./deploy.sh prod
```

## 常见问题

### 1. 数据库连接失败
- 检查PostgreSQL服务是否启动
- 验证数据库连接字符串
- 确认数据库用户权限

### 2. Redis连接失败
- 检查Redis服务是否启动
- 验证Redis连接URL
- 确认Redis配置

### 3. 前端构建失败
- 检查Node.js版本
- 清除node_modules重新安装
- 检查TypeScript类型错误

### 4. Docker容器启动失败
- 检查Docker服务状态
- 查看容器日志
- 验证环境变量配置

## 贡献指南

1. Fork项目
2. 创建功能分支
3. 提交更改
4. 推送到分支
5. 创建Pull Request

## 获取帮助

- 查看项目文档
- 提交Issue
- 联系开发团队

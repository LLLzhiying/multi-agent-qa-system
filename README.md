
# Multi-Agent QA System

多Agent协作知识问答系统 - 基于多个专业Agent协同工作，处理复杂的多领域问题。

## 项目简介

本项目实现了一个多Agent协作的智能问答系统，包含法律、技术、金融、医疗等多个专业Agent。当用户提出复杂问题时，系统会自动拆解任务并分配给相应Agent，最后汇总结果。

## 核心功能

- **多Agent协作**: 包含法律、技术、金融、医疗等专业Agent
- **智能任务分配**: 自动分析问题并分配给最适合的Agent
- **问题拆解**: 支持复杂问题的分解处理
- **长链推理**: 支持多轮对话和上下文记忆
- **结果汇总**: 多个Agent回答的智能聚合

## 技术架构

```
┌─────────────────────────────────────────────────────────┐
│                    用户查询入口                          │
└─────────────────────────┬───────────────────────────────┘
                          │
                          ▼
┌─────────────────────────────────────────────────────────┐
│              Task Allocator (任务分配器)                │
│  - 问题分析与分类                                        │
│  - Agent匹配与评分                                       │
│  - 复杂问题拆解                                          │
└─────────────────────────┬───────────────────────────────┘
                          │
          ┌───────────────┼───────────────┐
          ▼               ▼               ▼
┌─────────────────┐ ┌─────────────────┐ ┌─────────────────┐
│   LegalAgent    │ │   TechAgent     │ │  FinanceAgent   │
│    (法律Agent)   │ │   (技术Agent)   │ │   (金融Agent)   │
└─────────────────┘ └─────────────────┘ └─────────────────┘
          │               │               │
          ▼               ▼               ▼
┌─────────────────┐ ┌─────────────────┐ ┌─────────────────┐
│  MedicalAgent   │ │                 │ │                 │
│   (医疗Agent)   │ │                 │ │                 │
└─────────────────┘ └─────────────────┘ └─────────────────┘
                          │
                          ▼
┌─────────────────────────────────────────────────────────┐
│              Dialogue Manager (对话管理器)               │
│  - 对话历史管理                                          │
│  - 结果聚合与总结                                        │
│  - 上下文保持                                            │
└─────────────────────────┬───────────────────────────────┘
                          │
                          ▼
┌─────────────────────────────────────────────────────────┐
│                    回答输出                              │
└─────────────────────────────────────────────────────────┘
```

## 快速开始

### 环境要求

- Python 3.8+
- pip 20.0+

### 安装依赖

```bash
pip install -r requirements.txt
```

### 配置环境变量

```bash
cp .env.example .env
# 编辑 .env 文件，填入您的 API Key
```

### 运行命令行版本

```bash
python cli.py
```

### 运行API服务

```bash
python app.py
```

服务启动后访问: http://localhost:8000

## API接口

### 1. 获取所有Agent信息

```
GET /agents
```

响应示例:
```json
[
  {
    "name": "LegalAgent",
    "description": "专业法律知识问答Agent",
    "domain": "法律"
  }
]
```

### 2. 提交查询

```
POST /query
Content-Type: application/json

{
  "query": "我想了解合同纠纷的处理方式",
  "reset": false
}
```

响应示例:
```json
{
  "response": "根据法律知识：...",
  "confidence": 0.85,
  "source": "LegalAgent",
  "is_final": true
}
```

### 3. 重置对话

```
POST /reset
```

## 使用示例

```bash
$ python cli.py
=== Multi-Agent QA System ===
欢迎使用多Agent协作知识问答系统！
我包含法律、技术、金融、医疗等专业Agent。

请输入您的问题：如何处理合同纠纷？

==================================================
【回答来源】: LegalAgent
【置信度】: 0.85
【回答内容】:
根据法律知识：
- 合同纠纷：合同纠纷可通过协商、调解、仲裁或诉讼解决。建议先查看合同条款，明确双方权利义务。

==================================================

请输入您的问题：Python和Java有什么区别？

==================================================
【回答来源】: TechAgent
【置信度】: 0.88
【回答内容】:
根据技术知识：
- Python：Python是一种高级编程语言...
- Java：Java是跨平台编程语言...

==================================================
```

## 项目结构

```
multi-agent-qa-system/
├── agents/                    # Agent模块
│   ├── __init__.py
│   ├── base_agent.py          # Agent基类
│   ├── legal_agent.py         # 法律Agent
│   ├── tech_agent.py          # 技术Agent
│   ├── finance_agent.py       # 金融Agent
│   └── medical_agent.py       # 医疗Agent
├── core/                      # 核心模块
│   ├── __init__.py
│   ├── task_allocator.py      # 任务分配器
│   └── dialogue_manager.py    # 对话管理器
├── data/                      # 数据目录
├── app.py                     # FastAPI应用
├── cli.py                     # 命令行接口
├── requirements.txt           # 依赖列表
├── .env.example               # 环境变量示例
└── README.md                  # 项目说明
```

## 扩展指南

### 添加新Agent

1. 在 `agents/` 目录下创建新的Agent文件
2. 继承 `BaseAgent` 基类
3. 实现 `can_handle()` 和 `process()` 方法
4. 在 `agents/__init__.py` 中导出新Agent
5. 在 `app.py` 和 `cli.py` 中注册新Agent

```python
from agents import BaseAgent, AgentResponse

class CustomAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="CustomAgent",
            description="自定义Agent",
            domain="自定义领域"
        )
    
    def can_handle(self, query: str) -> float:
        # 返回处理能力评分 (0.0-1.0)
        return 0.8
    
    def process(self, query: str, context=None) -> AgentResponse:
        return AgentResponse(
            content="回答内容",
            confidence=0.85,
            source="CustomAgent"
        )
```

## 许可证

MIT License

## 贡献

欢迎提交Issue和Pull Request！

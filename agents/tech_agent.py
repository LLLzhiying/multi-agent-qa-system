
from .base_agent import BaseAgent, AgentResponse
from typing import Dict, Any, Optional

class TechAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="TechAgent",
            description="专业技术知识问答Agent，处理编程、技术架构等问题",
            domain="技术"
        )
        self.keywords = ["编程", "代码", "Python", "Java", "架构", "算法", "数据库",
                        "API", "前端", "后端", "云计算", "AI", "机器学习", "调试"]
    
    def can_handle(self, query: str) -> float:
        score = 0.0
        for keyword in self.keywords:
            if keyword.lower() in query.lower():
                score += 0.12
        return min(score, 1.0)
    
    def process(self, query: str, context: Optional[Dict[str, Any]] = None) -> AgentResponse:
        tech_knowledge = {
            "Python": "Python是一种高级编程语言，以简洁语法和丰富库著称，适用于数据科学、Web开发等领域。",
            "Java": "Java是跨平台编程语言，广泛用于企业级应用开发，具有强类型和面向对象特性。",
            "数据库设计": "数据库设计应遵循规范化原则，合理设计表结构和索引，确保数据完整性和查询效率。",
            "API设计": "RESTful API设计应遵循资源导向原则，使用合适的HTTP方法和状态码。",
            "机器学习": "机器学习是AI的分支，通过算法从数据中学习模式，包括监督学习、无监督学习等。"
        }
        
        response_content = "根据技术知识：\n"
        found = False
        for key, value in tech_knowledge.items():
            if key.lower() in query.lower():
                response_content += f"- {key}：{value}\n"
                found = True
        
        if not found:
            response_content = "我是技术专业Agent，您的问题涉及技术领域。建议提供具体技术问题，我可以为您解答编程、架构、算法等相关问题。"
        
        return AgentResponse(
            content=response_content,
            confidence=0.88,
            source="TechAgent"
        )

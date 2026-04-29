
from .base_agent import BaseAgent, AgentResponse
from typing import Dict, Any, Optional

class FinanceAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="FinanceAgent",
            description="专业金融知识问答Agent，处理投资、理财等金融问题",
            domain="金融"
        )
        self.keywords = ["投资", "理财", "股票", "基金", "债券", "银行", "利率",
                        "风险", "收益", "资产", "负债", "保险", "税务", "财务"]
    
    def can_handle(self, query: str) -> float:
        score = 0.0
        for keyword in self.keywords:
            if keyword in query:
                score += 0.12
        return min(score, 1.0)
    
    def process(self, query: str, context: Optional[Dict[str, Any]] = None) -> AgentResponse:
        finance_knowledge = {
            "股票投资": "股票投资具有较高风险，建议分散投资，了解公司基本面和市场趋势。",
            "基金理财": "基金是集合投资工具，由专业经理管理，适合风险承受能力较低的投资者。",
            "风险管理": "投资应遵循风险匹配原则，根据自身风险承受能力选择合适的投资产品。",
            "资产配置": "合理的资产配置应包括股票、债券、现金等多种资产，平衡风险与收益。",
            "保险规划": "保险是风险管理工具，应根据家庭情况配置意外险、医疗险、重疾险等。"
        }
        
        response_content = "根据金融知识：\n"
        found = False
        for key, value in finance_knowledge.items():
            if any(k in query for k in key.split("")):
                response_content += f"- {key}：{value}\n"
                found = True
        
        if not found:
            response_content = "我是金融专业Agent，您的问题涉及金融领域。关于投资、理财、风险管理等问题，建议咨询专业金融顾问。"
        
        return AgentResponse(
            content=response_content,
            confidence=0.82,
            source="FinanceAgent"
        )

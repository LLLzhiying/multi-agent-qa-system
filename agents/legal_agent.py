
from .base_agent import BaseAgent, AgentResponse
from typing import Dict, Any, Optional

class LegalAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="LegalAgent",
            description="专业法律知识问答Agent，处理法律相关问题",
            domain="法律"
        )
        self.keywords = ["法律", "合同", "诉讼", "法规", "条款", "权利", "义务", 
                        "赔偿", "纠纷", "仲裁", "法院", "律师", "法律责任"]
    
    def can_handle(self, query: str) -> float:
        score = 0.0
        for keyword in self.keywords:
            if keyword in query:
                score += 0.15
        return min(score, 1.0)
    
    def process(self, query: str, context: Optional[Dict[str, Any]] = None) -> AgentResponse:
        legal_knowledge = {
            "合同纠纷": "合同纠纷可通过协商、调解、仲裁或诉讼解决。建议先查看合同条款，明确双方权利义务。",
            "劳动仲裁": "劳动争议需先申请劳动仲裁，对仲裁结果不服可向法院起诉。仲裁时效为一年。",
            "消费者权益": "消费者享有安全权、知情权、选择权等，遇到消费纠纷可向消协投诉或起诉。",
            "知识产权": "专利、商标、著作权受法律保护，侵权需承担赔偿责任。"
        }
        
        response_content = "根据法律知识：\n"
        for key, value in legal_knowledge.items():
            if key in query or any(k in query for k in ["法律", "合同", "权益"]):
                response_content += f"- {key}：{value}\n"
        
        if response_content == "根据法律知识：\n":
            response_content = "我是法律专业Agent，您的问题涉及法律领域。根据中国法律相关规定，建议您咨询专业律师获取准确的法律意见。"
        
        return AgentResponse(
            content=response_content,
            confidence=0.85,
            source="LegalAgent"
        )

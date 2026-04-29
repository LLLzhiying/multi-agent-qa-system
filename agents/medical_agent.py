
from .base_agent import BaseAgent, AgentResponse
from typing import Dict, Any, Optional

class MedicalAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="MedicalAgent",
            description="专业医疗健康知识问答Agent，处理健康咨询问题",
            domain="医疗"
        )
        self.keywords = ["健康", "疾病", "症状", "治疗", "药物", "医院", "医生",
                        "体检", "养生", "营养", "运动", "疾病预防", "心理健康"]
    
    def can_handle(self, query: str) -> float:
        score = 0.0
        for keyword in self.keywords:
            if keyword in query:
                score += 0.12
        return min(score, 1.0)
    
    def process(self, query: str, context: Optional[Dict[str, Any]] = None) -> AgentResponse:
        medical_knowledge = {
            "健康体检": "定期体检有助于早期发现疾病，建议每年进行一次全面体检。",
            "疾病预防": "保持健康生活方式，均衡饮食、规律运动、充足睡眠是预防疾病的关键。",
            "心理健康": "关注心理健康，遇到困扰可寻求心理咨询师帮助，保持积极心态。",
            "合理用药": "用药需遵医嘱，不可自行增减药量，注意药物过敏风险。",
            "营养保健": "均衡饮食应包含蛋白质、碳水化合物、脂肪、维生素等营养素。"
        }
        
        response_content = "根据医疗健康知识：\n"
        found = False
        for key, value in medical_knowledge.items():
            if any(k in query for k in key.split("")):
                response_content += f"- {key}：{value}\n"
                found = True
        
        if not found:
            response_content = "我是医疗健康专业Agent，您的问题涉及健康领域。请注意：本信息仅供参考，不能替代专业医生诊断。如有健康问题，请及时就医。"
        
        return AgentResponse(
            content=response_content,
            confidence=0.80,
            source="MedicalAgent"
        )

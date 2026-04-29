
from typing import List, Dict, Any, Optional
from agents import BaseAgent, AgentResponse
from .task_allocator import TaskAllocator

class DialogueManager:
    def __init__(self, agents: List[BaseAgent]):
        self.task_allocator = TaskAllocator(agents)
        self.conversation_history: List[Dict[str, str]] = []
        self.max_history = 10
    
    def add_to_history(self, user_input: str, response: str):
        self.conversation_history.append({
            "user": user_input,
            "agent": response
        })
        if len(self.conversation_history) > self.max_history:
            self.conversation_history.pop(0)
    
    def get_context(self) -> str:
        context = ""
        for entry in self.conversation_history:
            context += f"用户：{entry['user']}\n助手：{entry['agent']}\n"
        return context
    
    def process_query(self, query: str) -> AgentResponse:
        sub_queries = self.task_allocator.decompose_query(query)
        
        if len(sub_queries) > 1:
            return self._handle_complex_query(sub_queries)
        else:
            return self._handle_single_query(query)
    
    def _handle_single_query(self, query: str) -> AgentResponse:
        agents = self.task_allocator.allocate_task(query)
        
        if not agents:
            return AgentResponse(
                content="抱歉，我无法处理您的问题。请尝试描述更具体的问题。",
                confidence=0.0,
                source="System",
                is_final=True
            )
        
        responses = []
        for agent in agents:
            context = self.get_context()
            response = agent.process(query, {"history": context})
            responses.append(response)
        
        if len(responses) == 1:
            final_response = responses[0]
            final_response.is_final = True
            self.add_to_history(query, final_response.content)
            return final_response
        else:
            return self._aggregate_responses(responses)
    
    def _handle_complex_query(self, sub_queries: List[str]) -> AgentResponse:
        results = []
        for sub_query in sub_queries:
            response = self._handle_single_query(sub_query)
            results.append(response.content)
        
        aggregated = "我来为您分步解答：\n\n"
        for i, result in enumerate(results, 1):
            aggregated += f"{i}. {result}\n\n"
        
        return AgentResponse(
            content=aggregated,
            confidence=0.85,
            source="Multi-Agent",
            is_final=True
        )
    
    def _aggregate_responses(self, responses: List[AgentResponse]) -> AgentResponse:
        aggregated = "综合多个专业Agent的回答：\n\n"
        for response in responses:
            aggregated += f"【{response.source}】\n{response.content}\n\n"
        
        return AgentResponse(
            content=aggregated,
            confidence=0.9,
            source="Aggregator",
            is_final=True
        )
    
    def reset_conversation(self):
        self.conversation_history = []

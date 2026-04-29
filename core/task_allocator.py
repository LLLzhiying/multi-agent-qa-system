
from typing import List, Dict, Any, Optional, Tuple
from agents import BaseAgent, AgentResponse

class TaskAllocator:
    def __init__(self, agents: List[BaseAgent]):
        self.agents = agents
        self.threshold = 0.3
    
    def analyze_query(self, query: str) -> List[Tuple[BaseAgent, float]]:
        agent_scores = []
        for agent in self.agents:
            score = agent.can_handle(query)
            if score >= self.threshold:
                agent_scores.append((agent, score))
        
        agent_scores.sort(key=lambda x: x[1], reverse=True)
        return agent_scores
    
    def allocate_task(self, query: str) -> List[BaseAgent]:
        scored_agents = self.analyze_query(query)
        
        if not scored_agents:
            return []
        
        primary_agent = scored_agents[0][0]
        candidates = [primary_agent]
        
        if len(scored_agents) > 1:
            for agent, score in scored_agents[1:]:
                if score >= scored_agents[0][1] * 0.7:
                    candidates.append(agent)
        
        return candidates
    
    def decompose_query(self, query: str) -> List[str]:
        keywords = ["和", "与", "以及", "还有", "同时", "另外", "并且"]
        sub_queries = []
        current_query = query
        
        for keyword in keywords:
            if keyword in current_query:
                parts = current_query.split(keyword)
                sub_queries.extend([p.strip() for p in parts if p.strip()])
                return sub_queries
        
        return [query]

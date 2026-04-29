
from agents import LegalAgent, TechAgent, FinanceAgent, MedicalAgent
from core import DialogueManager

def run_tests():
    print("=== Multi-Agent QA System Test Suite ===")
    
    agents = [
        LegalAgent(),
        TechAgent(),
        FinanceAgent(),
        MedicalAgent()
    ]
    
    dialogue_manager = DialogueManager(agents)
    
    test_cases = [
        ("如何处理合同纠纷？", "LegalAgent"),
        ("Python编程入门", "TechAgent"),
        ("投资理财建议", "FinanceAgent"),
        ("健康养生知识", "MedicalAgent"),
        ("合同纠纷和Python编程", "Multi-Agent")
    ]
    
    print("\n测试1: 单一Agent处理")
    for query, expected in test_cases[:4]:
        result = dialogue_manager.process_query(query)
        print(f"问题: {query}")
        print(f"来源: {result.source}, 置信度: {result.confidence:.2f}")
        print("-" * 40)
    
    print("\n测试2: 多Agent协作处理")
    result = dialogue_manager.process_query(test_cases[4][0])
    print(f"问题: {test_cases[4][0]}")
    print(f"来源: {result.source}")
    print(f"回答:\n{result.content}")
    print("-" * 40)
    
    print("\n测试完成！")

if __name__ == "__main__":
    run_tests()

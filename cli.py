
from agents import LegalAgent, TechAgent, FinanceAgent, MedicalAgent
from core import DialogueManager

def main():
    print("=== Multi-Agent QA System ===")
    print("欢迎使用多Agent协作知识问答系统！")
    print("我包含法律、技术、金融、医疗等专业Agent。")
    print("输入 'quit' 或 'exit' 退出系统。")
    print("输入 'reset' 重置对话。")
    print("-" * 50)
    
    agents = [
        LegalAgent(),
        TechAgent(),
        FinanceAgent(),
        MedicalAgent()
    ]
    
    dialogue_manager = DialogueManager(agents)
    
    while True:
        user_input = input("\n请输入您的问题：")
        
        if user_input.lower() in ["quit", "exit"]:
            print("感谢使用多Agent问答系统，再见！")
            break
        
        if user_input.lower() == "reset":
            dialogue_manager.reset_conversation()
            print("对话已重置。")
            continue
        
        result = dialogue_manager.process_query(user_input)
        
        print("\n" + "=" * 50)
        print(f"【回答来源】: {result.source}")
        print(f"【置信度】: {result.confidence:.2f}")
        print("【回答内容】:")
        print(result.content)
        print("=" * 50)

if __name__ == "__main__":
    main()

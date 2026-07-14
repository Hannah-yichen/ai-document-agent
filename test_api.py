"""
测试脚本 - 验证系统功能
"""
import requests
import os

# API地址
BASE_URL = "http://localhost:8000"

def test_upload():
    """测试上传文档"""
    print("=" * 50)
    print("测试1: 上传文档")
    print("=" * 50)
    
    # 创建测试文件
    test_file = "test_document.txt"
    with open(test_file, 'w', encoding='utf-8') as f:
        f.write("""
人工智能（Artificial Intelligence，简称AI）是计算机科学的一个分支，它试图理解智能的本质，并生产出一种新的能以与人类智能相似的方式做出反应的智能机器。

人工智能的定义：
人工智能是研究、开发用于模拟、延伸和扩展人的智能的理论、方法、技术及应用系统的一门新的技术科学。人工智能是计算机科学的一个分支，该领域的研究包括机器人、语言识别、图像识别、自然语言处理和专家系统等。

AI的主要应用领域：
1. 自然语言处理（NLP）：让计算机理解和处理人类语言
2. 计算机视觉：让计算机"看懂"图像和视频
3. 机器学习：让计算机从数据中学习规律
4. 深度学习：使用神经网络进行复杂模式识别
5. 强化学习：通过试错和奖励机制学习最优策略

当前AI的发展趋势：
- 大语言模型（LLM）如GPT系列、Claude等的快速发展
- 多模态AI：同时处理文本、图像、音频等多种模态
- AI Agent：能够自主执行任务的智能体系统
- RAG技术：检索增强生成，结合外部知识库提升回答质量
        """)
    
    with open(test_file, 'rb') as f:
        files = {'file': (test_file, f)}
        response = requests.post(f"{BASE_URL}/upload", files=files)
    
    print(f"状态码: {response.status_code}")
    print(f"响应: {response.json()}")
    
    # 删除测试文件
    os.remove(test_file)
    print()

def test_ask(question):
    """测试提问"""
    print("=" * 50)
    print(f"测试2: 提问 - {question}")
    print("=" * 50)
    
    response = requests.post(
        f"{BASE_URL}/ask",
        json={"question": question}
    )
    
    print(f"状态码: {response.status_code}")
    data = response.json()
    
    if response.status_code == 200:
        print(f"\n💡 答案:\n{data['answer']}")
        print(f"\n📚 信息来源数量: {len(data['sources'])}")
        for source in data['sources']:
            print(f"  [{source['index']}] {source['content'][:100]}...")
    else:
        print(f"❌ 错误: {data['detail']}")
    print()

def test_clear():
    """测试清空"""
    print("=" * 50)
    print("测试3: 清空文档")
    print("=" * 50)
    
    response = requests.delete(f"{BASE_URL}/clear")
    print(f"状态码: {response.status_code}")
    print(f"响应: {response.json()}")
    print()

if __name__ == "__main__":
    print("\n🚀 开始测试 AI Document Agent\n")
    
    try:
        # 测试上传
        test_upload()
        
        # 测试提问
        test_ask("什么是人工智能？")
        test_ask("AI有哪些应用领域？")
        test_ask("当前AI的发展趋势是什么？")
        
        # 测试清空
        test_clear()
        
        print("✅ 所有测试完成！")
        
    except requests.exceptions.ConnectionError:
        print("❌ 无法连接到服务，请确保服务已启动: uvicorn backend.main:app --reload")
    except Exception as e:
        print(f"❌ 测试失败: {e}")

from core.orchestrator import Orchestrator

if __name__ == "__main__":
    orch = Orchestrator()

    # 模拟一个技术故障场景
    result = orch.run(
        user_input="我的网站突然无法访问，nginx 服务好像挂了，怎么紧急恢复？",
        history="用户近期反馈服务器负载偏高。",
        user_sentiment="anxious",
        history_rate=0.8
    )

    print("=== 多 Agent 客服工单处理结果 ===")
    for k, v in result.items():
        print(f"{k}: {v}")
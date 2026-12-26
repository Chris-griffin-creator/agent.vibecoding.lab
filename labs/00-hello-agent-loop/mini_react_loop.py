"""
Lab 00: 60 行看懂 Agent 的核心心脏 —— ReAct 循环（Thought -> Action -> Observation）
================================================================================
目标：不依赖任何第三方库，用纯 Python 模拟一个“能自己决定调用工具”的最小 Agent，
并把每一步的内部状态保存为 trace.json，方便用同目录的 visualizer.html 可视化查看！
"""

import json
from pathlib import Path
from typing import Callable


# 1. 定义 Agent 可用的“工具箱”（Tool Registry）
# 关键逻辑：Agent 本身不擅长精确计算或查实时数据，所以把外部函数登记成“字典”，
# 用工具名（字符串）映射到真正的 Python 函数。
def tool_calc(expression: str) -> str:
    """安全的极简四则运算工具（演示用）"""
    allowed = set("0123456789+-*/(). ")
    if not set(expression).issubset(allowed):
        return "错误：包含不支持的字符"
    return str(eval(expression))


def tool_lookup_price(item: str) -> str:
    """模拟查数据库/API 的工具"""
    prices = {"咖啡": "28", "三明治": "19", "牛角包": "15"}
    return prices.get(item.strip(), "未找到该商品")


def tool_apply_discount(amount_str: str) -> str:
    """满 50 减 10 折扣工具"""
    amount = float(amount_str)
    final_amount = amount - 10 if amount >= 50 else amount
    return str(int(final_amount) if final_amount.is_integer() else final_amount)


TOOLS: dict[str, Callable[[str], str]] = {
    "lookup_price": tool_lookup_price,
    "calc": tool_calc,
    "apply_discount": tool_apply_discount,
}


# 2. 模拟大模型（Mock LLM）的“单步决策函数”
# 关键逻辑：真实的 Agent 里，这里就是调用 LLM API；
# 模型每一步只看当前“记忆列表（scratchpad）”，然后决定：
#   - 要么输出一个 {"action": 工具名, "action_input": 参数}
#   - 要么信息够了，输出 {"final_answer": 最终回答}
def mock_llm_decide(question: str, scratchpad: list[dict]) -> dict:
    seen_steps = len(scratchpad)
    if seen_steps == 0:
        return {
            "thought": "用户问两杯咖啡加一个三明治多少钱，我先查咖啡单价。",
            "action": "lookup_price",
            "action_input": "咖啡",
        }
    if seen_steps == 1:
        return {
            "thought": "知道了咖啡是 28 元，接下来查三明治单价。",
            "action": "lookup_price",
            "action_input": "三明治",
        }
    if seen_steps == 2:
        coffee = scratchpad[0]["observation"]
        sandwich = scratchpad[1]["observation"]
        return {
            "thought": f"咖啡 {coffee} 元、三明治 {sandwich} 元，交给计算器算总价避免心算出错。",
            "action": "calc",
            "action_input": f"{coffee} * 2 + {sandwich}",
        }
    if seen_steps == 3:
        total = scratchpad[2]["observation"]
        return {
            "thought": f"原价 {total} 元，再调满 50 减 10 折扣工具算出实付金额。",
            "action": "apply_discount",
            "action_input": total,
        }
    final_price = scratchpad[3]["observation"]
    return {
        "thought": "已经拿到折后实付金额，可以结束循环并回复用户了。",
        "final_answer": f"两杯咖啡加一个三明治原价 {scratchpad[2]['observation']} 元，满 50 减 10 后实付 {final_price} 元。",
    }


# 3. Agent 的核心引擎：while / for 循环（注意必须有 max_steps 防止死循环！）
def run_agent(question: str, max_steps: int = 6) -> list[dict]:
    scratchpad: list[dict] = []  # 短期记忆：记录每一步的思考、动作、工具返回结果

    print(f"用户问题：{question}\n" + "=" * 50)
    for step in range(1, max_steps + 1):
        decision = mock_llm_decide(question, scratchpad)
        print(f"[Step {step}] Thought: {decision['thought']}")

        # 终止条件：一旦模型给出 final_answer，跳出循环
        if "final_answer" in decision:
            record = {"step": step, **decision}
            scratchpad.append(record)
            print(f"[Step {step}] Final Answer: {decision['final_answer']}")
            break

        # 工具路由分发：根据模型给的字符串找到对应函数并执行
        tool_name = decision["action"]
        tool_input = decision["action_input"]
        tool_fn = TOOLS.get(tool_name)
        observation = (
            tool_fn(tool_input) if tool_fn else f"错误：未知工具 {tool_name}"
        )

        print(f"[Step {step}] Action: {tool_name}({tool_input}) -> Observation: {observation}")

        # 关键一步：把观察结果写回 scratchpad，下一轮循环模型就能“看见”它！
        scratchpad.append(
            {
                "step": step,
                "thought": decision["thought"],
                "action": tool_name,
                "action_input": tool_input,
                "observation": observation,
            }
        )

    return scratchpad


if __name__ == "__main__":
    trace = run_agent("买两杯咖啡和一个三明治一共多少钱？")
    out_file = Path(__file__).parent / "trace.json"
    out_file.write_text(json.dumps(trace, ensure_ascii=False, indent=2), encoding="utf-8")
    print("=" * 50)
    print(f"执行轨迹已保存至：{out_file}")

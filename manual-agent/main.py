import argparse
from time import perf_counter
from agent.loop import run_agent
from baseline import one_shot_answer


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("goal")
    parser.add_argument("--mode", choices=["agent", "oneshot"], default="agent")
    args = parser.parse_args()
    started = perf_counter()
    if args.mode == "oneshot":
        print(one_shot_answer(args.goal))
        print("LLM calls: 1; lookup actions: 0")
    else:
        state = run_agent(args.goal)
        for item in state.trace:
            print(f"Step {item['step']}: {item['decision']} -> {item['observation']}")
        print(state.final_answer)
        print(f"LLM calls: {state.llm_calls}; stop: {state.stop_reason}")
    print(f"Time: {perf_counter() - started:.2f} s")


if __name__ == "__main__":
    main()

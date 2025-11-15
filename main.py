import json
from src.sort_manager import SortManager

def main():
    manager = SortManager()
    with open("input.txt") as f:
        test_cases = json.load(f)["test_cases"]

    for idx, case in enumerate(test_cases, 1):
        algo = case["algorithm"]
        order = case["order"]
        ascending = True if order.lower() == "ascending" else False
        data = case["data"]
        result = manager.sort(data, algo, ascending)
        print(f"Test Case {idx}: Algorithm={algo}, Order={order}")
        print(f"Input: {data}")
        print(f"Output: {result}\n")

if __name__ == "__main__":
    main()

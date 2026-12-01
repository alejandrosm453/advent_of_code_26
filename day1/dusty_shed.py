from pathlib import Path
import math

def parse_input() -> list[int]:
    input: list[int] = []
    with open(Path(__file__).parent / 'input.txt') as text:
        for line in text:
            input.append(int(line))
    return input

def first_star(IDList: list[int]) -> int:
    IDDict: dict[int, int] = {}
    for ID in IDList:
        if ID not in IDDict:
            IDDict[ID] = 0
        IDDict[ID] = IDDict[ID] + 1
    sorted_ids: list[int] = sorted(IDDict, key=lambda k: IDDict[k], reverse=True)
    result: int = math.prod(sorted_ids[:3])
    return result

def main() -> None:
    IDList: list[int] = parse_input()
    print(first_star(IDList))
    return

if __name__ == '__main__':
    main() # "test"
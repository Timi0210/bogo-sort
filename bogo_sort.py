#!/usr/bin/env python3
"""Bogo Sort（猴子排序 / 随机排序）——赤石科技荣誉出品。

原理简单粗暴：每次都把整个数组重新随机打乱，然后检查是否排好；
没排好就继续打乱，直到蒙对为止。

用法：
    python3 bogo_sort.py 3 1 2          # 排这几个数
    python3 bogo_sort.py -q 5 4 3 2 1   # -q 安静模式，不打印每次打乱过程
    python3 bogo_sort.py                # 不带参数：运行后按提示输入数字
    python3 bogo_sort.py -s 42 3 1 2    # 固定随机种子，方便复现
"""

import random
import sys


def is_sorted(items):
    """检查是否从小到大排好。"""
    return all(items[i] <= items[i + 1] for i in range(len(items) - 1))


def bogo_sort(items, verbose=True):
    """每次打乱整个数组，直到恰好排好。返回 (结果, 打乱次数)。"""
    shuffle_count = 0
    total = len(items)
    print(f"开始随机排序：{items}（所有可能排列共 {_factorial(total)} 种）")
    while not is_sorted(items):
        random.shuffle(items)
        shuffle_count += 1
        if verbose:
            print(f"第 {shuffle_count} 次打乱：{items}  {'← 排好了！' if is_sorted(items) else ''}")
    if shuffle_count == 0:
        print("一开始就排好了，运气不错（其实根本没打乱）。")
    else:
        print(f"第 {shuffle_count} 次蒙对了，结果是 {items}。")
    return items, shuffle_count


def _factorial(n):
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def main():
    args = sys.argv[1:]
    quiet = False
    seed = None
    numbers = []
    i = 0
    while i < len(args):
        if args[i] == "-q":
            quiet = True
            i += 1
        elif args[i] == "-s":
            seed = int(args[i + 1])
            i += 2
        else:
            numbers.append(int(args[i]))
            i += 1

    if seed is not None:
        random.seed(seed)
    if not numbers:
        raw = input("输入要排序的数字（空格或逗号分隔）: ").strip()
        if raw:
            try:
                numbers = [int(x) for x in raw.replace("，", " ").replace(",", " ").split()]
            except ValueError:
                sys.exit("里面混进了不是整数的东西，排不了。")
        else:
            print("没输入，那就排默认示例 [3, 1, 2]。")
            numbers = [3, 1, 2]

    bogo_sort(numbers, verbose=not quiet)
    print("——赤石科技荣誉出品")


if __name__ == "__main__":
    main()

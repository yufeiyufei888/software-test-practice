"""
练习脚本 3：写一个函数，接收列表返回去重排序后的结果
"""


def dedup_and_sort(items, reverse=False):
    """
    接收一个列表，去重后排序返回
    参数：
        items  : 输入列表
        reverse: True=降序, False=升序（默认）
    返回：
        去重并排序后的新列表
    """
    unique_sorted = sorted(set(items), reverse=reverse)
    return unique_sorted


if __name__ == "__main__":
    # 测试数据
    test_list = [5, 3, 1, 3, 5, 2, 8, 2, 9, 1, 7, 4, 6, 8]

    print("=" * 50)
    print(f"原始列表：{test_list}")
    print(f"去重升序：{dedup_and_sort(test_list)}")
    print(f"去重降序：{dedup_and_sort(test_list, reverse=True)}")
    print("=" * 50)

    # 也测一下字符串列表
    str_list = ["python", "pytest", "postman", "python", "git", "mysql", "git"]
    print(f"\n原始列表：{str_list}")
    print(f"去重升序：{dedup_and_sort(str_list)}")
    print(f"去重降序：{dedup_and_sort(str_list, reverse=True)}")
    print("=" * 50)

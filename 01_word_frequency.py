"""
练习脚本 1：读取文本文件并统计词频
"""
import os

def count_word_frequency(filepath):
    """读取文件，统计每个单词出现的次数，按频率从高到低输出"""
    word_count = {}

    with open(filepath, 'r', encoding='utf-8') as f:
        for line in f:
            # 转小写并按空格拆分
            words = line.strip().lower().split()
            for word in words:
                word_count[word] = word_count.get(word, 0) + 1

    # 按频率降序排序
    sorted_words = sorted(word_count.items(), key=lambda x: x[1], reverse=True)

    print("=" * 50)
    print("词频统计结果（从高到低）")
    print("=" * 50)
    for word, count in sorted_words:
        print(f"  {word:20s} → {count} 次")
    print("=" * 50)

    return sorted_words


if __name__ == "__main__":
    # 读取同目录下的 sample_text.txt
    script_dir = os.path.dirname(os.path.abspath(__file__))
    filepath = os.path.join(script_dir, "sample_text.txt")
    count_word_frequency(filepath)

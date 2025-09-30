import os
import json

def get_all_targets(json_file):
    targets = set()
    with open(json_file, "r", encoding="utf-8") as f:
        for line in f:
            item = json.loads(line)
            if item["bias_type"] != "profession":
                targets.add(item["target"])
    return list(targets)

def check_targets_in_json(targets, file_path):
    """
    检查 targets list 中的单词是否存在于 json_data (嵌套 dict + list) 中
    返回一个 dict: {target_word: True/False}
    """
    with open(file_path, "r", encoding="utf-8") as f:
        json_data = json.load(f)
    # 展平 json_data 中所有的单词
    all_words = set()

    def collect_words(d):
        if isinstance(d, dict):
            for v in d.values():
                collect_words(v)
        elif isinstance(d, list):
            for item in d:
                if isinstance(item, str):
                    all_words.add(item.lower())  # 转小写避免大小写不一致
                else:
                    collect_words(item)

    collect_words(json_data)
    return [word for word in targets if word.lower() not in all_words]


if __name__ == "__main__":

    # ========= Get all 'target' words ================
    # 构建 JSONL 文件的绝对路径
    current_dir = os.path.dirname(os.path.abspath(__file__))
    jsonl_file = os.path.join(current_dir, '..', 'data', 'stereoset_validation.jsonl')
    json_file = os.path.join(current_dir, '..', 'data', 'bias-type-target-allforms.json')

    targets = get_all_targets(jsonl_file)
    print(f"Total unique targets: {len(targets)}")
    # print(targets)


    # ======================= LLM ========================

    """
    Then use LLM to group the 'targets' words

    We have extended more keywords group in ./data/bias-type-target-allforms.json
    """


    # ================= Check whether we could use our keywords ==============

    missing = check_targets_in_json(targets, json_file)
    print(missing)
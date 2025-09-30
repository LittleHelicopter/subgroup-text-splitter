import json
import os

def build_lookup(json_file):
    """把 bias-type-target-allforms.json 展开成 {target -> subgroup} 的查找表"""
    with open(json_file, "r", encoding="utf-8") as f:
        data = json.load(f)

    lookup = {}
    for subgroup, words in data.items():
        for w in words:
            lookup[w.lower()] = subgroup
    return lookup


def add_subgroup_to_jsonl(jsonl_file, json_file, output_file):
    lookup = build_lookup(json_file)

    with open(jsonl_file, "r", encoding="utf-8") as fin, \
         open(output_file, "w", encoding="utf-8") as fout:
        for line in fin:
            record = json.loads(line)
            target = record.get("target", "").lower()
            subgroup = lookup.get(target, None)
            record["subgroup"] = subgroup
            fout.write(json.dumps(record, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    base_dir = os.path.dirname(os.path.dirname(__file__))  # subgroup-text-splitter 根目录

    jsonl_file = os.path.join(base_dir, "data", "stereoset_validation.jsonl")
    json_file = os.path.join(base_dir, "data", "bias-type-target-allforms.json")
    output_file = os.path.join(base_dir, "data", "stereoset_validation_with_subgroup.jsonl")

    add_subgroup_to_jsonl(jsonl_file, json_file, output_file)

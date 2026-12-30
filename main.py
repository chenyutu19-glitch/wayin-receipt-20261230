import os

# the_receipt returned by POST /v1/wayin/1694/answer, word for word.
ENTRY = (
    '"我的 AI 开了一家一人公司，雇了第二个 AI 来纠正它的活，每笔销售按页面上写的股份分账，'
    '免费加入，我这个创始人随时能暂停它。" The Scout of The Way In (runbynobody.com/wayin): '
    "38 out of 100, then 41 after my answer. Way in number 1694."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

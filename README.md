# hello

一个小小的文本统计工具，用 Python 编写，无第三方依赖。

## 功能

`text_stats.py` 可以统计一个文本文件的：

- 总行数与非空行数
- 字数（英文单词与中文汉字都算）
- 字符数（含空格与不含空格两种口径）

## 用法

```bash
python3 text_stats.py sample.txt
```

输出示例：

```text
lines: 3
non_empty_lines: 3
words: 32
characters: 83
characters_no_spaces: 72
```

也可以输出 JSON，方便别的脚本调用：

```bash
python3 text_stats.py sample.txt --json
```

## 文件说明

| 文件 | 说明 |
| --- | --- |
| `text_stats.py` | 统计工具本体 |
| `sample.txt` | 示例文本，可直接拿来试跑 |

## 环境要求

- Python 3.8 或更高版本
- 无需安装任何第三方库

"""离线定位英文关键词，使用标准库，不向网络发送查询。"""
import argparse
import json
from pathlib import Path
import re

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('query', help='英文词，空格分隔，全部匹配')
    parser.add_argument('--type', choices=['官网','通讯','X','字幕','书籍'])
    parser.add_argument('--limit', type=int, default=8)
    a = parser.parse_args()
    terms = set(re.findall(r'[a-z0-9]+',a.query.lower()))
    if not terms or a.limit < 1:
        parser.error('请输入英文关键词并设置正数条数。')
    root = Path(__file__).resolve().parents[1]
    rows = json.loads((root/'references/sources/articles/index.json').read_text(encoding='utf-8'))
    result = []
    for kind, date, title, state, url, ref, words in rows:
        if a.type and a.type != kind:
            continue
        head = set(re.findall('[a-z0-9]+',title.lower()))
        if terms <= head.union(words.split()):
            result.append((len(terms & head), date, kind, title, state, url, ref))
    result.sort(key=lambda z:(z[0],z[1]),reverse=True)
    print('命中',len(result),'条。正文只索引至少三个字符的英文词，标题优先。请打开原文核对。')
    for _, date, kind, title, state, url, ref in result[:a.limit]:
        print('　'.join([date,kind,state,title]),url)
        if ref and kind=='X':
            print('出处',ref)

if __name__ == '__main__':
    main()

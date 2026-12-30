"""index.html のサイト名を各サイトのトップページへのリンクにする。
何度実行しても結果は同じ。サイトを追加したら SITES に1行足す。"""
import re

SITES = {
    '秋田県ソフトテニス連盟': 'https://www.soft-tennis.com/akita/',
    '秋田県小学生ソフトテニス協議会': 'https://akita-jst.com/',
    '秋田県小学生ソフトテニス協議会(大会日程)': 'https://akita-jst.com/',
    '秋田県ソフトテニス連盟中学生支部': 'https://akita-softtennis-jrh.net/',
    '秋田県・秋田市中学校体育連盟': 'https://www.akita-chuta.com/',
    'TSC秋田(東北中学校ソフトテニス指導者協議会)': 'https://tscakita.jimdofree.com/',
}
CSS = ('  .site h2 a { color:inherit; text-decoration:underline; '
       'text-decoration-color:rgba(128,128,128,.6); text-underline-offset:3px; }\n')


def link(m):
    url = SITES.get(m.group(1))
    if not url:
        print('リンク先が未登録:', m.group(1))
        return m.group(0)
    return f'<h2><a href="{url}" target="_blank" rel="noopener">{m.group(1)}</a>'


with open('index.html', encoding='utf-8', newline='') as f:
    s = f.read()
s = re.sub(r'<h2><span>([^<]*)</span>', link, s)
if '.site h2 a {' not in s:
    s = s.replace('  .site h2 .meta {', CSS + '  .site h2 .meta {', 1)
with open('index.html', 'w', encoding='utf-8', newline='') as f:
    f.write(s)

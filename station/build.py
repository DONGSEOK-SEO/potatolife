# 완행역 페이지 만들기: python3 build.py  (회사 정보와 모양은 ../evo-squadron 것을 함께 쓴다)
import json, re, subprocess
C = json.load(open('../evo-squadron/company.json', encoding='utf-8'))
C['effective_station'] = '2026년 12월 28일'  # 처음 올리는 날로 맞춘다
CSS = open('../evo-squadron/style.css', encoding='utf-8').read()
def fill(t):
    t = t.replace('○○@○○', C['email']).replace('성명: ○○○', '성명: ' + C['ceo'])
    for k, v in C.items(): t = t.replace('{' + k + '}', v)
    return t
NAV = '<nav><a href="index.html" class="brand">완행역</a><a href="privacy.html">개인정보처리방침</a><a href="../">디에스컨설팅</a></nav>'
FOOT = fill('<footer><p>{company} ({company_en}) · 대표자 {ceo} · 사업자등록번호 {bizno} · 통신판매업 {ecom}<br>주소 {address} · 문의 <a href="mailto:{email}">{email}</a></p><p>© 2026 {company_en}. All rights reserved.</p></footer>')
def page(name, title, body):
    html = f'<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><meta name="description" content="완행역 - 1984년 산골 간이역 역장이 되는 이야기 게임"><style>{CSS}</style></head><body>{NAV}<main>{body}</main>{FOOT}</body></html>'
    assert not re.search(r'○|\{[a-z_]+\}', re.sub(r'<style>.*?</style>', '', html)), name
    open(name, 'w', encoding='utf-8').write(html)
md = fill(open('privacy.md', encoding='utf-8').read())
doc = subprocess.run(['pandoc', '-f', 'markdown', '-t', 'html'], input=md, capture_output=True, text=True, check=True).stdout
page('privacy.html', '완행역 개인정보처리방침', f'<article class="doc">{doc}</article>')
page('index.html', '완행역', fill(open('home.html', encoding='utf-8').read()))

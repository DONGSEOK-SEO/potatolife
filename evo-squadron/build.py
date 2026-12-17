# 사이트 만들기: python3 build.py  (company.json 값으로 ○○ 칸을 채워 html 생성)
import json, subprocess, re, pathlib
C = json.load(open('company.json', encoding='utf-8'))
CSS = open('style.css', encoding='utf-8').read()
NAV = '<nav><a href="index.html" class="brand">진화 비행단</a><a href="terms.html">이용약관</a><a href="privacy.html">개인정보처리방침</a><a href="refund.html">환불 정책</a><a href="../">디에스컨설팅</a></nav>'
def foot():
    return f'<footer><p>{C["company"]} ({C["company_en"]}) · 대표자 {C["ceo"]} · 사업자등록번호 {C["bizno"]} · 통신판매업 {C["ecom"]}<br>주소 {C["address"]} · 문의 <a href="mailto:{C["email"]}">{C["email"]}</a></p><p>© 2026 {C["company_en"]}. All rights reserved.</p></footer>'
def fill(t):
    t = t.replace('20○○년 ○월 ○일', C['effective'])
    t = t.replace('○○@○○', C['email']).replace('○○○-○○-○○○○○', C['bizno']).replace('○○○○-○○○○-○○○○ (또는 면제 사유)', C['ecom'])
    t = t.replace('대표자: ○○○', '대표자: ' + C['ceo']).replace('성명: ○○○', '성명: ' + C['ceo']).replace('주소: ○○', '주소: ' + C['address'])
    return t
def page(title, body):
    return f'<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title} · 진화 비행단</title><meta name="description" content="진화 비행단 - {C["company"]}가 만든 성장형 비행 슈팅 게임"><style>{CSS}</style></head><body>{NAV}<main>{body}</main>{foot()}</body></html>'
for name, title in [('terms', '이용약관'), ('privacy', '개인정보처리방침'), ('refund', '유료 상품·환불 정책')]:
    md = fill(open(name + '.md', encoding='utf-8').read())
    html = subprocess.run(['pandoc', '-f', 'markdown', '-t', 'html'], input=md, capture_output=True, text=True, check=True).stdout
    open(name + '.html', 'w', encoding='utf-8').write(page(title, '<article class="doc">' + html + '</article>'))
open('index.html', 'w', encoding='utf-8').write(page('진화 비행단', fill(open('home.html', encoding='utf-8').read()).replace('{email}', C['email']).replace('{company}', C['company'])))
left = [f for f in pathlib.Path('.').glob('*.html') if '○' in f.read_text(encoding='utf-8')]
print('빈칸 남은 파일:', [str(f) for f in left] or '없음')

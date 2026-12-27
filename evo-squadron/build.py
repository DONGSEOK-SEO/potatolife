# 사이트 만들기: python3 build.py  (company.json 값으로 ○○ 칸을 채워 html 생성)
# 한국어: *.md, home.html → *.html / 영어: en/*.md, en/home.html → en/*.html (한국어판이 우선한다고 표시)
import json, subprocess, re, pathlib
C = json.load(open('company.json', encoding='utf-8'))
CSS = open('style.css', encoding='utf-8').read()
L = {
  'ko': dict(dir='', lang='ko', brand='진화 비행단', nav=[('terms.html', '이용약관'), ('privacy.html', '개인정보처리방침'), ('refund.html', '환불 정책')], home_link=('../', '디에스컨설팅'), switch=('en/', 'English'),
             desc=f'진화 비행단 - {C["company"]}가 만든 성장형 비행 슈팅 게임', pages=[('terms', '이용약관'), ('privacy', '개인정보처리방침'), ('refund', '유료 상품·환불 정책'), ('delete-account', '계정·데이터 삭제'), ('privacy-20261221', '이전 개인정보처리방침(2026년 12월 21일 시행)')]),
  'en': dict(dir='en/', lang='en', brand='Evo Squadron', nav=[('terms.html', 'Terms'), ('privacy.html', 'Privacy'), ('refund.html', 'Refunds')], home_link=('../../', 'DS Consulting'), switch=('../', '한국어'),
             desc=f'Evo Squadron - a growth flight shooter by {C["company_en"]}', pages=[('terms', 'Terms of Service'), ('privacy', 'Privacy Policy'), ('refund', 'Paid Items and Refund Policy'), ('delete-account', 'Account and Data Deletion'), ('privacy-20261221', 'Previous Privacy Policy (effective December 21, 2026)')]),
}
def nav(x):
    links = ''.join(f'<a href="{h}">{t}</a>' for h, t in x['nav'])
    return f'<nav><a href="index.html" class="brand">{x["brand"]}</a>{links}<a href="{x["home_link"][0]}">{x["home_link"][1]}</a><a href="{x["switch"][0]}" hreflang="{"en" if x["lang"] == "ko" else "ko"}">{x["switch"][1]}</a></nav>'
def foot(x):
    if x['lang'] == 'en':
        return f'<footer><p>{C["company_en"]} ({C["company"]}) · Representative {C["ceo_en"]} · Business registration no. {C["bizno"]} · Mail-order business report {C["ecom_en"]}<br>Address {C["address_en"]} · Contact <a href="mailto:{C["email"]}">{C["email"]}</a></p><p>© 2026 {C["company_en"]}. All rights reserved.</p></footer>'
    return f'<footer><p>{C["company"]} ({C["company_en"]}) · 대표자 {C["ceo"]} · 사업자등록번호 {C["bizno"]} · 통신판매업 {C["ecom"]}<br>주소 {C["address"]} · 문의 <a href="mailto:{C["email"]}">{C["email"]}</a></p><p>© 2026 {C["company_en"]}. All rights reserved.</p></footer>'
def fill(t):
    t = t.replace('20○○년 ○월 ○일', C['effective'])
    t = t.replace('○○@○○', C['email']).replace('○○○-○○-○○○○○', C['bizno']).replace('○○○○-○○○○-○○○○ (또는 면제 사유)', C['ecom'])
    t = t.replace('대표자: ○○○', '대표자: ' + C['ceo']).replace('성명: ○○○', '성명: ' + C['ceo']).replace('주소: ○○', '주소: ' + C['address'])
    for k, v in C.items(): t = t.replace('{' + k + '}', v)
    return t
def page(x, title, body):
    return f'<!DOCTYPE html><html lang="{x["lang"]}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title} · {x["brand"]}</title><meta name="description" content="{x["desc"]}"><style>{CSS}</style></head><body>{nav(x)}<main>{body}</main>{foot(x)}</body></html>'
for x in L.values():
    for name, title in x['pages']:
        md = fill(open(x['dir'] + name + '.md', encoding='utf-8').read())
        html = subprocess.run(['pandoc', '-f', 'markdown', '-t', 'html'], input=md, capture_output=True, text=True, check=True).stdout
        open(x['dir'] + name + '.html', 'w', encoding='utf-8').write(page(x, title, '<article class="doc">' + html + '</article>'))
    open(x['dir'] + 'index.html', 'w', encoding='utf-8').write(page(x, x['brand'], fill(open(x['dir'] + 'home.html', encoding='utf-8').read())))
left = [f for f in pathlib.Path('.').rglob('*.html') if f.name != 'home.html' and re.search(r'○|\{[a-z_]+\}', f.read_text(encoding='utf-8'))]
print('빈칸 남은 파일:', [str(f) for f in left] or '없음')

"""写真家ページの並びと文字を新しい形にする。本文・リンク先・出典は変えない。何度実行しても同じ結果。
リポジトリ直下で: python3 scripts/layout_photographer_pages.py [--check] ページ.html ...
1 目次を概要の上へ 2「作品を見る」を「関連する写真家・運動」の上へ 3 名前の下にサイト紹介 4 作品欄の定型文を短く 5 共通CSS"""
import re,sys,html
ABOUT={1:'写真家を名前で覚えるためではなく、写真表現の何を変えたのかを読む写真史サイト。',0:'Not a site for memorizing photographers by name, but for reading what each of them changed in photography.'}
OLD={1:'本サイトでは作品画像を掲載していません。下記の公式アーカイブで作品をご覧ください。',0:'This site does not display work images.'}
NEW={1:'作品画像は著作権に配慮して掲載していません。下記の公式ページでご覧ください。',0:'Images are not reproduced here out of respect for copyright. Please view the works on the official pages below.'}
NOTE={1:'本サイトでは作品画像を掲載していません|作品画像を各美術館',0:'This site does not (display work|reproduce)|View works on official'}
SEC=re.compile(r'[ \t]*<section class="ph-section"[^>]*>(?:(?!<section).)*?</section>\n*',re.S)
def cut(t,mark):
    for m in SEC.finditer(t):
        if re.search(r'ph-section__num">\s*§ '+mark,m[0]): return m
def body(t):
    m=t[t.find('<main'):t.find('</main>')]
    m=re.sub(r'<p class="ph-works-note">.*?</p>|<li class="toc-section"><a href="#works">.*?</li>','',m,flags=re.S)
    return sorted(re.findall(r'href="([^"]*)"',m)),sorted(x for x in (html.unescape(re.sub(r'<[^>]+>','',l)).strip() for l in m.split('\n')) if x)
def update(t,ja):
    if 'photographer-type.css' not in t:
        t=t.replace('</head>','<link rel="stylesheet" href="/styles/photographer-type.css">\n</head>',1)
    if 'ph-hero__about' not in t:
        t,c=re.subn(r'(<div class="ph-hero__meta-row">.*?</div>[ \t]*\n?)',lambda m:m[1]+f'    <p class="ph-hero__about">{ABOUT[ja]}</p>\n',t,count=1,flags=re.S); assert c==1,'meta-row'
    m=re.search(r'[ \t]*<details class="ph-toc".*?</details>\n*',t,re.S); a=t.index('<div class="ph-abstract">')
    if m.start()>a:
        t=t[:m.start()]+t[m.end():]; a=t.rfind('\n',0,t.index('<div class="ph-abstract">'))+1
        t=t[:a]+m[0].rstrip('\n')+'\n\n'+t[a:]
    w=cut(t,'WORKS'); 
    if w:
        s=w[0].rstrip('\n'); s=re.sub(r'<section class="ph-section"[^>]*>','<section class="ph-section" id="works">',s,count=1)
        p=re.search(r'<p class="ph-works-note">(.*?)</p>',s,re.S)
        if p and re.match(NOTE[ja],p[1].strip()) and s.count('ph-works-note')==1: s=s.replace(p[1],NEW[ja])
        t=t[:w.start()]+t[w.end():]; r=cut(t,'REL') or cut(t,'REF') or cut(t,'SRC'); t=t[:r.start()]+s+'\n\n'+t[r.start():]
        if 'href="#works"' not in t:
            t=re.sub(r'(<ol class="toc-list">.*?)([ \t]*</ol>)',lambda m:m[1].rstrip()+'\n            <li class="toc-section"><a href="#works"><span class="toc-num">§ WORKS</span> '+('作品を見る' if ja else 'View Works')+'</a></li>\n'+m[2],t,count=1,flags=re.S)
    return t
if __name__=='__main__':
    bad=0
    for f in [a for a in sys.argv[1:] if a!='--check']:
        t=open(f,encoding='utf8').read(); ja=int(not f.startswith('en/'))
        
        try: n=update(t,ja); assert update(n,ja)==n,'再実行で変わる'
        except Exception as e: bad+=1; print('✗ 個別対応',f,repr(e)[:90]); continue
        same=body(t)==body(n)
        if not same: bad+=1; print('✗ 本文かリンクに差',f); continue
        if '--check' not in sys.argv: open(f,'w',encoding='utf8').write(n)
    print('枚数',len(sys.argv)-1,'差のあるページ',bad)

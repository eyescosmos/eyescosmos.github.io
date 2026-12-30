#!/usr/bin/env python3
from __future__ import annotations

import json
import os
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path
import unicodedata
import html
import re
from urllib.parse import quote, urlparse

REPO = Path(__file__).resolve().parent.parent
SITE = "https://eyescosmos.com"
GA_ID = "G-2VRTV8BZEJ"
ASSET_VERSION = "20260517a"
GLOBAL_SEARCH_VERSION = "20260508a"
OGP_IMAGE_URL = f"{SITE}/assets/ogp-default.png"
TRUSTED_SOURCE_HOSTS = {
    "americanart.si.edu",
    "archive.artic.edu",
    "artic.edu",
    "artplatform.go.jp",
    "collections.eastman.org",
    "domonken-kinenkan.jp",
    "eastman.org",
    "getty.edu",
    "hasselbladfoundation.org",
    "henricartierbresson.org",
    "icp.org",
    "loc.gov",
    "metmuseum.org",
    "moma.org",
    "nga.gov",
    "smarthistory.org",
    "tate.org.uk",
    "topmuseum.jp",
    "vam.ac.uk",
    "whitney.org",
}
NON_PHOTOGRAPHER_IDS = {
    "charles-wirgman",
    "fabian-marti",
    "gabriel-orozco",
}

EN_PHOTOGRAPHER_SLUG_OVERRIDES = {
    "jp-横山松三郎": "yokoyama-matsusaburo",
    "jp-冨重利平": "tomishige-rihei",
    "jp-冨重徳次": "tomishige-tokuji",
    "jp-鹿島清兵衛": "kajima-seibei",
    "jp-亀井茲明": "koreaki-kamei",
    "jp-屋須弘平": "kohei-yasu",
    "jp-鳥居龍蔵": "ryuzo-torii",
    "jp-福原信三": "shinzo-fukuhara",
    "jp-野島康三": "yasuzo-nojima",
    "jp-中山岩太": "iwata-nakayama",
    "jp-安井仲治": "nakaji-yasui",
    "jp-植田正治": "shoji-ueda",
    "jp-金丸重嶺": "shigene-kanamaru",
    "jp-鈴木八郎": "hachiro-suzuki",
    "jp-長谷川伝次郎": "denjiro-hasegawa",
    "jp-影山光洋": "koyo-kageyama",
}

CARD_LEAD_OVERRIDES = {
    "nicephore-niepce": {
        "ja": "世界最古の写真《ル・グラの窓からの眺め》とヘリオグラフィーによって、写真の発明史に決定的な位置を占めた人物。",
        "en": "A pioneer of heliography whose View from the Window at Le Gras is central to the history of the first surviving photograph.",
    },
    "daguerre": {
        "ja": "ダゲレオタイプを通じて写真術を社会に広めた人物。銀板写真、都市の視覚、1839年の公開制度から写真の出発点を考える。",
        "en": "The inventor associated with the daguerreotype, whose process helped bring photography into public use in 1839.",
    },
    "talbot": {
        "ja": "カロタイプとネガ・ポジ法によって、写真を複製可能なメディアへ導いた人物。『自然の鉛筆』から写真集の始まりもたどる。",
        "en": "A key figure in the calotype and negative-positive process, connecting early photography to reproducibility and the photographic book.",
    },
    "david-octavius-hill": {
        "ja": "ロバート・アダムソンとの協働により、カロタイプを肖像と社会記録へ展開した人物。ニューヘブンの漁師たちの連作も重要。",
        "en": "Known for his collaboration with Robert Adamson, Hill helped turn calotype portraiture toward social presence and early documentary form.",
    },
    "robert-adamson": {
        "ja": "ヒルとの協働で、カロタイプを肖像・労働・地域社会の記録へ広げた写真家。初期写真の表現力を大きく押し広げた。",
        "en": "A photographer whose collaboration with Hill gave calotype photography unusual depth in portraiture, labor, and social record.",
    },
    "fenton": {
        "ja": "クリミア戦争を撮影した初期戦争写真の代表的存在。戦場を記録する写真が、報道・国家・世論とどう結びついたかを示す。",
        "en": "One of the central figures in early war photography, known for his Crimean War images and Valley of the Shadow of Death.",
    },
    "legray": {
        "ja": "海景写真とコンビネーション・プリントによって、初期写真に技術的精度と絵画的構成をもたらした写真家。",
        "en": "A leading figure in early photographic art, known for seascapes and combination printing that joined technical control with visual drama.",
    },
    "nadar": {
        "ja": "肖像写真、気球による航空写真、地下撮影を横断した写真家。十九世紀パリの文化人と都市空間を写真に結びつけた。",
        "en": "A photographer of portraits, balloons, aerial views, and underground spaces, linking nineteenth-century celebrity culture with experimental photography.",
    },
    "alexander-gardner": {
        "ja": "南北戦争写真を通じて、戦場の死、記録の編集、写真の証拠性を問い直した写真家。アンティータムの記録でも知られる。",
        "en": "A Civil War photographer whose images of Antietam and photographic publications raised questions about evidence, staging, and historical memory.",
    },
    "brady": {
        "ja": "肖像スタジオと撮影チームを通じて、南北戦争の視覚記録を組織した写真家。戦争写真とメディア体制の接点を示す。",
        "en": "A portrait studio figure who organized one of the major photographic records of the American Civil War.",
    },
    "beato": {
        "ja": "幕末日本、横浜写真、手彩色写真を通じて、十九世紀の東アジア像を形成した写真家。戦争写真から観光的イメージまでを横断する。",
        "en": "A photographer associated with Bakumatsu Japan, Yokohama photography, hand-colored prints, and nineteenth-century images of Asia.",
    },
    "timothy-osullivan": {
        "ja": "南北戦争とアメリカ西部測量を撮影した写真家。地形、戦場、国家的調査が写真の視線をどう変えたかを示す。",
        "en": "A photographer of the Civil War and American West surveys whose images later became important to discussions of topographic landscape photography.",
    },
}

ERA_SEO_OVERRIDES = {
    "1839": {
        "ja": {
            "title": "1839–1860s｜写真の発明・カロタイプ・初期戦争写真｜写真の座標",
            "description": "1839–1860sの写真史を、ニエプス、ダゲール、タルボット、フェントン、ベアトらを通じて、写真の発明、カロタイプ、肖像写真、戦争写真からたどる。",
        },
        "en": {
            "title": "1839–1860s | Invention of Photography, Calotype and Early War Photography | Photo Coordinates",
            "description": "Explore photography from 1839 to the 1860s through Niépce, Daguerre, Talbot, Fenton, Beato and others, from invention to calotype, portraiture and war photography.",
        },
    },
}

COUNTRY_META = {
    "FR": {"ja_code": "FR", "ja_name": "フランス", "en_name": "France", "slug": "france", "flag": "🇫🇷"},
    "GB": {"ja_code": "GB", "ja_name": "イギリス", "en_name": "United Kingdom", "slug": "united-kingdom", "flag": "🇬🇧"},
    "US": {"ja_code": "US", "ja_name": "アメリカ", "en_name": "United States", "slug": "united-states", "flag": "🇺🇸"},
    "IT / GB": {"ja_code": "IT / GB", "ja_name": "イタリア / イギリス", "en_name": "Italy / United Kingdom", "slug": "italy-united-kingdom", "flag": "🇮🇹 🇬🇧"},
    "GB / US": {"ja_code": "GB / US", "ja_name": "イギリス / アメリカ", "en_name": "United Kingdom / United States", "slug": "united-kingdom-united-states", "flag": "🇬🇧 🇺🇸"},
    "DK / US": {"ja_code": "DK / US", "ja_name": "デンマーク / アメリカ", "en_name": "Denmark / United States", "slug": "denmark-united-states", "flag": "🇩🇰 🇺🇸"},
    "DE": {"ja_code": "DE", "ja_name": "ドイツ", "en_name": "Germany", "slug": "germany", "flag": "🇩🇪"},
    "JP": {"ja_code": "JP", "ja_name": "日本", "en_name": "Japan", "slug": "japan", "flag": "🇯🇵"},
    "BR": {"ja_code": "BR", "ja_name": "ブラジル", "en_name": "Brazil", "slug": "brazil", "flag": "🇧🇷"},
    "CA": {"ja_code": "CA", "ja_name": "カナダ", "en_name": "Canada", "slug": "canada", "flag": "🇨🇦"},
    "CH": {"ja_code": "CH", "ja_name": "スイス", "en_name": "Switzerland", "slug": "switzerland", "flag": "🇨🇭"},
    "HU": {"ja_code": "HU", "ja_name": "ハンガリー", "en_name": "Hungary", "slug": "hungary", "flag": "🇭🇺"},
    "RU": {"ja_code": "RU", "ja_name": "ロシア", "en_name": "Russia", "slug": "russia", "flag": "🇷🇺"},
    "LU / US": {"ja_code": "LU / US", "ja_name": "ルクセンブルク / アメリカ", "en_name": "Luxembourg / United States", "slug": "luxembourg-united-states", "flag": "🇱🇺 🇺🇸"},
    "US / GB": {"ja_code": "US / GB", "ja_name": "アメリカ / イギリス", "en_name": "United States / United Kingdom", "slug": "united-states-united-kingdom", "flag": "🇺🇸 🇬🇧"},
    "US / FR": {"ja_code": "US / FR", "ja_name": "アメリカ / フランス", "en_name": "United States / France", "slug": "united-states-france", "flag": "🇺🇸 🇫🇷"},
    "HU / DE": {"ja_code": "HU / DE", "ja_name": "ハンガリー / ドイツ", "en_name": "Hungary / Germany", "slug": "hungary-germany", "flag": "🇭🇺 🇩🇪"},
}

MOVEMENT_NAME_OVERRIDES_EN = {
    "カロタイプ": "Calotype",
    "ヘリオグラフィー": "Heliography",
    "写真石版": "Photolithography",
    "建築写真": "Architectural Photography",
    "明治ドキュメンタリー": "Meiji Documentary",
    "肖像写真": "Portrait Photography",
}
YEAR_OVERRIDES = {
    "ansel-adams": "1902-1984",
    "arthur-rothstein": "1915-1985",
    "ben-shahn": "1898-1969",
    "bill-brandt": "1904-1983",
    "brassai": "1899-1984",
    "david-seymour": "1911-1956",
    "francois-kollar": "1904-1979",
    "helen-levitt": "1913-2009",
    "jack-delano": "1914-1997",
    "john-vachon": "1914-1975",
    "jp-影山光洋": "1907-1981",
    "jp-植田正治": "1913-2000",
    "jp-金丸重嶺": "1900-1977",
    "jp-鈴木八郎": "1900-1985",
    "jp-長谷川伝次郎": "1894-1976",
    "manuel-alvarez-bravo": "1902-2002",
    "marcel-bovis": "1904-1997",
    "margaret-bourke-white": "1904-1971",
    "minor-white": "1908-1976",
    "robert-doisneau": "1912-1994",
    "russell-lee": "1903-1986",
}
ACTIVITY_YEAR_RE = re.compile(r"\d{3,4}s(?:–|-)?(?:\s*/\s*\d{3,4}年代)?")
INLINE_LINK_RE = re.compile(r"\[\[(p|m):([^|\]]+)\|([^\]]+)\]\]")

COUNTRY_BASE_META = {
    "AL": {"ja_name": "アルバニア", "en_name": "Albania", "slug": "albania", "flag": "🇦🇱"},
    "AR": {"ja_name": "アルゼンチン", "en_name": "Argentina", "slug": "argentina", "flag": "🇦🇷"},
    "AT": {"ja_name": "オーストリア", "en_name": "Austria", "slug": "austria", "flag": "🇦🇹"},
    "AU": {"ja_name": "オーストラリア", "en_name": "Australia", "slug": "australia", "flag": "🇦🇺"},
    "BE": {"ja_name": "ベルギー", "en_name": "Belgium", "slug": "belgium", "flag": "🇧🇪"},
    "BR": {"ja_name": "ブラジル", "en_name": "Brazil", "slug": "brazil", "flag": "🇧🇷"},
    "CA": {"ja_name": "カナダ", "en_name": "Canada", "slug": "canada", "flag": "🇨🇦"},
    "CH": {"ja_name": "スイス", "en_name": "Switzerland", "slug": "switzerland", "flag": "🇨🇭"},
    "CN": {"ja_name": "中国", "en_name": "China", "slug": "china", "flag": "🇨🇳"},
    "CZ": {"ja_name": "チェコ", "en_name": "Czech Republic", "slug": "czech-republic", "flag": "🇨🇿"},
    "DE": {"ja_name": "ドイツ", "en_name": "Germany", "slug": "germany", "flag": "🇩🇪"},
    "DK": {"ja_name": "デンマーク", "en_name": "Denmark", "slug": "denmark", "flag": "🇩🇰"},
    "ES": {"ja_name": "スペイン", "en_name": "Spain", "slug": "spain", "flag": "🇪🇸"},
    "FI": {"ja_name": "フィンランド", "en_name": "Finland", "slug": "finland", "flag": "🇫🇮"},
    "FR": {"ja_name": "フランス", "en_name": "France", "slug": "france", "flag": "🇫🇷"},
    "GB": {"ja_name": "イギリス", "en_name": "United Kingdom", "slug": "united-kingdom", "flag": "🇬🇧"},
    "HU": {"ja_name": "ハンガリー", "en_name": "Hungary", "slug": "hungary", "flag": "🇭🇺"},
    "IE": {"ja_name": "アイルランド", "en_name": "Ireland", "slug": "ireland", "flag": "🇮🇪"},
    "IR": {"ja_name": "イラン", "en_name": "Iran", "slug": "iran", "flag": "🇮🇷"},
    "IT": {"ja_name": "イタリア", "en_name": "Italy", "slug": "italy", "flag": "🇮🇹"},
    "JP": {"ja_name": "日本", "en_name": "Japan", "slug": "japan", "flag": "🇯🇵"},
    "KE": {"ja_name": "ケニア", "en_name": "Kenya", "slug": "kenya", "flag": "🇰🇪"},
    "KR": {"ja_name": "韓国", "en_name": "South Korea", "slug": "south-korea", "flag": "🇰🇷"},
    "LB": {"ja_name": "レバノン", "en_name": "Lebanon", "slug": "lebanon", "flag": "🇱🇧"},
    "LT": {"ja_name": "リトアニア", "en_name": "Lithuania", "slug": "lithuania", "flag": "🇱🇹"},
    "LU": {"ja_name": "ルクセンブルク", "en_name": "Luxembourg", "slug": "luxembourg", "flag": "🇱🇺"},
    "MA": {"ja_name": "モロッコ", "en_name": "Morocco", "slug": "morocco", "flag": "🇲🇦"},
    "MK": {"ja_name": "北マケドニア", "en_name": "North Macedonia", "slug": "north-macedonia", "flag": "🇲🇰"},
    "ML": {"ja_name": "マリ", "en_name": "Mali", "slug": "mali", "flag": "🇲🇱"},
    "MX": {"ja_name": "メキシコ", "en_name": "Mexico", "slug": "mexico", "flag": "🇲🇽"},
    "NG": {"ja_name": "ナイジェリア", "en_name": "Nigeria", "slug": "nigeria", "flag": "🇳🇬"},
    "NL": {"ja_name": "オランダ", "en_name": "Netherlands", "slug": "netherlands", "flag": "🇳🇱"},
    "NO": {"ja_name": "ノルウェー", "en_name": "Norway", "slug": "norway", "flag": "🇳🇴"},
    "PL": {"ja_name": "ポーランド", "en_name": "Poland", "slug": "poland", "flag": "🇵🇱"},
    "RO": {"ja_name": "ルーマニア", "en_name": "Romania", "slug": "romania", "flag": "🇷🇴"},
    "RU": {"ja_name": "ロシア", "en_name": "Russia", "slug": "russia", "flag": "🇷🇺"},
    "SE": {"ja_name": "スウェーデン", "en_name": "Sweden", "slug": "sweden", "flag": "🇸🇪"},
    "SK": {"ja_name": "スロバキア", "en_name": "Slovakia", "slug": "slovakia", "flag": "🇸🇰"},
    "UA": {"ja_name": "ウクライナ", "en_name": "Ukraine", "slug": "ukraine", "flag": "🇺🇦"},
    "US": {"ja_name": "アメリカ", "en_name": "United States", "slug": "united-states", "flag": "🇺🇸"},
    "VE": {"ja_name": "ベネズエラ", "en_name": "Venezuela", "slug": "venezuela", "flag": "🇻🇪"},
    "VN": {"ja_name": "ベトナム", "en_name": "Vietnam", "slug": "vietnam", "flag": "🇻🇳"},
    "ZA": {"ja_name": "南アフリカ", "en_name": "South Africa", "slug": "south-africa", "flag": "🇿🇦"},
}
FEATURED_PHOTOGRAPHER_IDS = [
    "daguerre",
    "fenton",
    "beato",
    "nadar",
    "stieglitz",
    "strand",
    "cartierbresson",
    "hiroshi-sugimoto",
]
MOVEMENT_TAXONOMY = {
    "featured": [],
    "aliases": {},
    "excluded": [],
    "reconsider": [],
}
VISIBLE_MOVEMENT_SET: set[str] = set()
MOVEMENT_ALIAS_MAP: dict[str, str] = {}
EXCLUDED_MOVEMENT_SET: set[str] = set()
RECONSIDER_MOVEMENT_SET: set[str] = set()

JAPANESE_READING_OVERRIDES = {
    "domon": "どもんけん",
    "araki": "あらきのぶよし",
    "tomatsu": "とまつしょうめい",
    "moriyama": "もりやまだいどう",
    "takeji-iwamiya": "いわみやたけじ",
    "kikuji-kawada": "かわだきくじ",
    "masahisa-fukase": "ふかせまさひさ",
    "jp-横山松三郎": "よこやままつさぶろう",
    "jp-冨重利平": "とみしげりへい",
    "jp-冨重徳次": "とみしげとくじ",
    "jp-鹿島清兵衛": "かしませいべえ",
    "jp-亀井茲明": "かめいこれあき",
    "jp-屋須弘平": "やすこうへい",
    "jp-鳥居龍蔵": "とりいりゅうぞう",
    "jp-福原信三": "ふくはらしんぞう",
    "jp-野島康三": "のじまやすぞう",
    "jp-中山岩太": "なかやまいわた",
    "jp-安井仲治": "やすいなかじ",
    "jp-植田正治": "うえだしょうじ",
    "jp-金丸重嶺": "かなまるしげね",
    "jp-鈴木八郎": "すずきはちろう",
    "jp-長谷川伝次郎": "はせがわでんじろう",
    "jp-影山光洋": "かげやまこうよう",
    "takeyoshi-tanuma": "たぬまたけよし",
    "hideo-haga": "はがひでお",
    "eikoh-hosoe": "ほそええいこう",
    "kishin-shinoyama": "しのやまきしん",
    "takuma-nakahira": "なかひらたくま",
    "hiroshi-sugimoto": "すぎもとひろし",
    "issei-suda": "すだいっせい",
    "kazuyoshi-nomachi": "のまちかずよし",
    "mitsuaki-iwago": "いわごうみつあき",
    "miyako-ishiuchi": "いしうちみやこ",
    "yoshino-oishi": "おおいしよしの",
    "keizo-kitajima": "きたじまけいぞう",
    "hiromi-tsuchida": "つちだひろみ",
    "yasumasa-morimura": "もりむらやすまさ",
    "rinko-kawauchi": "かわうちりんこ",
    "takashi-yasumura": "やすむらたかし",
    "naoya-hatakeyama": "はたけやまなおや",
    "wang-qingsong": "おうけいしょう",
    "yang-fudong": "ようふくとう",
    "jikei-sato": "さとうじけい",
    "norihiko-matsumoto": "まつもとのりひこ",
    "yurie-nagashima": "ながしまゆりえ",
    "mika-ninagawa": "にながわみか",
    "taiji-matsue": "まつえたいじ",
    "lieko-shiga": "しがりえこ",
    "noriko-hayashi": "はやしのりこ",
    "daisuke-yokota": "よこただいすけ",
    "tokuko-ushioda": "うしおだとくこ",
}

GOJUON_ROWS = {
    "ア": set("あいうえおぁぃぅぇぉゔ"),
    "カ": set("かきくけこがぎぐげご"),
    "サ": set("さしすせそざじずぜぞ"),
    "タ": set("たちつてとだぢづでど"),
    "ナ": set("なにぬねの"),
    "ハ": set("はひふへほばびぶべぼぱぴぷぺぽ"),
    "マ": set("まみむめも"),
    "ヤ": set("やゆよゃゅょ"),
    "ラ": set("らりるれろ"),
    "ワ": set("わをんゎ"),
}


def eval_js(files: list[str], expression: str):
    source = ["(function(){", "var window = this;"]
    for rel in files:
        source.append((REPO / rel).read_text(encoding="utf-8"))
    source.append(f"console.log(JSON.stringify({expression}));")
    source.append("})();")
    proc = subprocess.run(
        ["osascript", "-l", "JavaScript"],
        input="\n".join(source).encode("utf-8"),
        capture_output=True,
        check=True,
    )
    payload = proc.stderr.decode("utf-8") or proc.stdout.decode("utf-8")
    return json.loads(payload)


def eval_site_js_object(object_name: str):
    source = (REPO / "scripts/site.js").read_text(encoding="utf-8")
    match = re.search(rf"const {re.escape(object_name)} = (\{{.*?\n\}});", source, re.S)
    if not match:
        return {}
    proc = subprocess.run(
        ["osascript", "-l", "JavaScript"],
        input=f"const {object_name} = {match.group(1)};\nconsole.log(JSON.stringify({object_name}));".encode("utf-8"),
        capture_output=True,
        check=True,
    )
    payload = proc.stderr.decode("utf-8") or proc.stdout.decode("utf-8")
    return json.loads(payload)


def configure_movement_taxonomy(taxonomy: dict | None):
    global MOVEMENT_TAXONOMY, VISIBLE_MOVEMENT_SET, MOVEMENT_ALIAS_MAP, EXCLUDED_MOVEMENT_SET, RECONSIDER_MOVEMENT_SET
    MOVEMENT_TAXONOMY = taxonomy or {
        "featured": [],
        "aliases": {},
        "excluded": [],
        "reconsider": [],
    }
    VISIBLE_MOVEMENT_SET = set(MOVEMENT_TAXONOMY.get("featured") or [])
    MOVEMENT_ALIAS_MAP = dict(MOVEMENT_TAXONOMY.get("aliases") or {})
    EXCLUDED_MOVEMENT_SET = set(MOVEMENT_TAXONOMY.get("excluded") or [])
    RECONSIDER_MOVEMENT_SET = set(MOVEMENT_TAXONOMY.get("reconsider") or [])


def canonical_movement_name(name: str | None) -> str | None:
    if not name:
        return None
    canonical = MOVEMENT_ALIAS_MAP.get(name, name)
    if canonical in EXCLUDED_MOVEMENT_SET or canonical in RECONSIDER_MOVEMENT_SET:
        return None
    if VISIBLE_MOVEMENT_SET and canonical not in VISIBLE_MOVEMENT_SET:
        return None
    return canonical


def visible_movement_values(photographer: dict, enrichments: dict | None = None) -> list[str]:
    values = []
    seen = set()
    enrichment = (enrichments or {}).get(photographer.get("id"), {})
    for movement in (photographer.get("movements") or []) + (enrichment.get("extraMovements") or []):
        canonical = canonical_movement_name(movement)
        if not canonical or canonical in seen:
            continue
        seen.add(canonical)
        values.append(canonical)
    return values


def ensure_country_meta(nationality: str) -> dict | None:
    code = (nationality or "").strip()
    if not code:
        return None
    if code in COUNTRY_META:
        return COUNTRY_META[code]
    parts = [part.strip() for part in code.split("/") if part.strip()]
    if not parts:
        return None
    part_meta = [COUNTRY_BASE_META.get(part) for part in parts]
    if any(meta is None for meta in part_meta):
        return None
    meta = {
        "ja_code": code,
        "ja_name": " / ".join(meta["ja_name"] for meta in part_meta if meta),
        "en_name": " / ".join(meta["en_name"] for meta in part_meta if meta),
        "slug": "-".join(meta["slug"] for meta in part_meta if meta),
        "flag": " ".join(meta["flag"] for meta in part_meta if meta),
    }
    COUNTRY_META[code] = meta
    return meta


def photographer_country_code(photographer: dict, enrichments: dict, country_overrides: dict) -> str:
    enrichment = enrichments.get(photographer.get("id"), {})
    country_override = country_overrides.get(photographer.get("id"), {})
    return (
        enrichment.get("countryCode")
        or enrichment.get("nationality")
        or country_override.get("countryCode")
        or country_override.get("nationality")
        or photographer.get("nationality")
        or ""
    )


def esc(text: str) -> str:
    return html.escape(text or "")


def parse_inline_link_nodes(text: str, lang: str, movements_meta: dict | None = None):
    value = str(text or "")
    nodes = []
    last_index = 0
    for match in INLINE_LINK_RE.finditer(value):
        if match.start() > last_index:
            nodes.append(value[last_index:match.start()])
        link_type, target, label = match.groups()
        href = ""
        if link_type == "p":
            href = photographer_path({"id": target}, lang)
        elif link_type == "m":
            href = movement_path(target, lang, movements_meta or {})
        if href:
            nodes.append({"text": label, "href": href})
        else:
            nodes.append(label)
        last_index = match.end()
    if last_index < len(value):
        nodes.append(value[last_index:])
    return nodes or [value]


def strip_inline_link_tokens(text: str) -> str:
    return INLINE_LINK_RE.sub(lambda match: match.group(3), str(text or ""))


def render_inline_nodes(nodes, lang: str = "ja", movements_meta: dict | None = None) -> str:
    if isinstance(nodes, str):
        nodes = parse_inline_link_nodes(nodes, lang, movements_meta)
    if not isinstance(nodes, list):
        return esc(str(nodes or ""))
    parts = []
    for node in nodes:
        if isinstance(node, str):
            parts.append(esc(node))
        elif isinstance(node, dict):
            text = esc(str(node.get("text") or ""))
            href = node.get("href")
            if href:
                class_name = node.get("class") or "taxonomy-inline-link"
                parts.append(f'<a class="{esc(class_name)}" href="{esc(str(href))}">{text}</a>')
            else:
                parts.append(text)
    return "".join(parts)


def paragraph_payload(paragraph, lang: str, movements_meta: dict | None = None) -> tuple[object, list[str] | None, bool]:
    if isinstance(paragraph, dict):
        if "nodes" in paragraph:
            return paragraph.get("nodes") or [], paragraph.get("cites"), bool(paragraph.get("noCite"))
        if "text" in paragraph:
            return parse_inline_link_nodes(paragraph.get("text") or "", lang, movements_meta), paragraph.get("cites"), bool(paragraph.get("noCite"))
    if isinstance(paragraph, str):
        return parse_inline_link_nodes(paragraph, lang, movements_meta), None, False
    return paragraph, None, False


def citation_sup_html(numbers: list[int]) -> str:
    if not numbers:
        return ""
    numbers = numbers[:1]
    links = "".join(
        f'<a href="#cite-{number}" aria-label="Source {number}">*{number}</a>'
        for number in numbers
    )
    return f'<sup class="sup-ref">{links}</sup>'


def render_content_section(
    section: dict,
    lang: str,
    movements_meta: dict,
    source_lookup: dict[str, dict],
    used_sources: list[dict],
    source_cursor_box: list[int],
) -> str:
    heading = section.get("heading") or ""
    paragraphs = section.get("paragraphs") or []
    rendered_segments = []
    for paragraph in paragraphs:
        if not paragraph:
            continue
        nodes, cite_keys, no_cite = paragraph_payload(paragraph, lang, movements_meta)
        numbers = []
        if not no_cite:
            resolved = []
            if cite_keys:
                for key in cite_keys:
                    source = source_lookup.get(str(key))
                    if source and source not in resolved:
                        resolved.append(source)
            elif used_sources:
                resolved = [used_sources[source_cursor_box[0] % len(used_sources)]]
                source_cursor_box[0] += 1
            numbers = [used_sources.index(source) + 1 for source in resolved]
        rendered_segments.append(render_inline_nodes(nodes, lang, movements_meta) + citation_sup_html(numbers))
    paragraph_parts = []
    current: list[str] = []
    current_len = 0
    target_len = 620 if lang == "ja" else 900
    min_len = 360 if lang == "ja" else 520
    for segment in rendered_segments:
        plain_len = len(re.sub(r"<[^>]+>", "", segment))
        if current and current_len >= min_len and current_len + plain_len > target_len:
            paragraph_parts.append(f'          <p>{"".join(current)}</p>')
            current = []
            current_len = 0
        current.append((" " if current else "") + segment)
        current_len += plain_len
    if current:
        paragraph_parts.append(f'          <p>{"".join(current)}</p>')
    paragraph_html = "\n".join(paragraph_parts)
    return f'''        <section class="section taxonomy-detail-section">
          <h2>{esc(heading)}</h2>
{paragraph_html}
        </section>'''


def prepare_source_records(sources: list[dict]) -> list[dict]:
    prepared = []
    for source in sources:
        url = str(source.get("url") or "").strip()
        label = str(source.get("label") or "").strip()
        if not url or not label:
            continue
        prepared.append({
            "id": str(source.get("id") or url),
            "label": label,
            "url": url,
        })
    return prepared


def render_movement_detail_html(sections: list[dict], sources: list[dict], lang: str, movements_meta: dict) -> str:
    prepared_sources = prepare_source_records(sources)
    source_lookup = {}
    for source in prepared_sources:
        source_lookup[source["id"]] = source
        source_lookup[source["url"]] = source
    total_paragraphs = sum(
        1
        for section in sections
        for paragraph in (section.get("paragraphs") or [])
        if paragraph and not (isinstance(paragraph, dict) and paragraph.get("noCite"))
    )
    used_sources = prepared_sources[:total_paragraphs]
    source_cursor_box = [0]
    parts = [
        render_content_section(section, lang, movements_meta, source_lookup, used_sources, source_cursor_box)
        for section in sections
        if section
    ]
    used_numbers = [
        int(match)
        for part in parts
        for match in re.findall(r'href="#cite-(\d+)"', part)
    ]
    if used_numbers:
        used_sources = used_sources[:max(used_numbers)]
    if used_sources:
        source_items = "\n".join(
            f'            <div class="cite-item" id="cite-{index}"><div class="cite-num">*{index}</div><a href="{esc(source["url"])}" rel="noopener" target="_blank">{esc(source["label"])}</a></div>'
            for index, source in enumerate(used_sources, start=1)
        )
        source_title = "Sources" if lang == "en" else "出典"
        parts.append(
            f'''        <section class="section taxonomy-sources">
          <h2>{esc(source_title)}</h2>
          <div class="sources">
{source_items}
          </div>
        </section>'''
        )
    return "\n".join(parts)


def ascii_slug(text: str) -> str:
    value = unicodedata.normalize("NFKD", text or "").encode("ascii", "ignore").decode("ascii")
    value = value.lower().replace("&", " and ").replace("+", " plus ")
    value = re.sub(r"[^a-z0-9]+", "-", value)
    return value.strip("-") or "movement"


def movement_slug(name: str, lang: str = "ja", movements_meta: dict | None = None) -> str:
    name = canonical_movement_name(name) or name or ""
    if lang == "en":
        label = localized_movement_name(name, movements_meta or {}, "en")
        return ascii_slug(label)
    return re.sub(r"[^A-Za-z\u3000-\u9fff]", "", name or "")


def photographer_path(photographer: dict, lang: str) -> str:
    slug = EN_PHOTOGRAPHER_SLUG_OVERRIDES.get(photographer["id"], photographer["id"]) if lang == "en" else photographer["id"]
    return f"/{'en/' if lang == 'en' else ''}photographers/{slug}.html"


def era_path(era_id: str, lang: str) -> str:
    return f"/{'en/' if lang == 'en' else ''}eras/{era_id}.html"


def country_path(nationality: str, lang: str) -> str:
    meta = ensure_country_meta(nationality) or {}
    slug = meta.get("slug", "unknown")
    return f"/{'en/' if lang == 'en' else ''}countries/{slug}.html"


def movement_path(name: str, lang: str, movements_meta: dict | None = None) -> str:
    canonical = canonical_movement_name(name)
    if not canonical:
        return ""
    return f"/{'en/' if lang == 'en' else ''}movements/{movement_slug(canonical, lang, movements_meta)}.html"


def display_name(photographer: dict, lang: str) -> str:
    return photographer.get("name") if lang == "en" else (photographer.get("nameJa") or photographer.get("name") or "")


def display_alt_name(photographer: dict, lang: str) -> str:
    return photographer.get("nameJa") if lang == "en" else (photographer.get("name") or "")


def katakana_to_hiragana(text: str) -> str:
    chars = []
    for char in text:
        code = ord(char)
        if 0x30A1 <= code <= 0x30F6:
            chars.append(chr(code - 0x60))
        else:
            chars.append(char)
    return "".join(chars)


def normalized_japanese_reading(photographer: dict) -> str:
    override = JAPANESE_READING_OVERRIDES.get(photographer.get("id"))
    if override:
        return override

    name = (photographer.get("nameJa") or photographer.get("name") or "").strip()
    if not name:
        return ""

    paren_match = re.search(r"[（(]([ァ-ヶーぁ-ん]+(?:[・･][ァ-ヶーぁ-ん]+)*)[）)]", name)
    if paren_match:
        return katakana_to_hiragana(paren_match.group(1)).replace("・", "").replace("･", "")

    name = re.sub(r"^[A-Za-zＡ-Ｚａ-ｚ0-9０-９\.\-・･\s]+", "", name)
    name = katakana_to_hiragana(name)
    return name


def gojuon_heading_from_reading(reading: str) -> str:
    text = (reading or "").strip()
    if not text:
        return "#"
    for char in text:
        if char in "ー・･ ":
            continue
        for heading, chars in GOJUON_ROWS.items():
            if char in chars:
                return heading
        if re.match(r"[a-z]", char):
            return char.upper()
        if re.match(r"[A-Z]", char):
            return char
    return "#"


def japanese_sort_key(photographer: dict) -> str:
    reading = normalized_japanese_reading(photographer)
    if reading:
        return reading
    return katakana_to_hiragana((display_name(photographer, "ja") or "").lower())


def display_country_code(photographer: dict) -> str:
    nationality = photographer.get("nationality") or ""
    meta = ensure_country_meta(nationality) or {}
    return meta.get("ja_code") or nationality or "—"


def country_label(nationality: str, lang: str) -> str:
    meta = ensure_country_meta(nationality) or {}
    return meta.get("en_name") if lang == "en" else meta.get("ja_name") or nationality


def country_flag(nationality: str) -> str:
    return (ensure_country_meta(nationality) or {}).get("flag", "")


def era_short_label(era: dict, lang: str) -> str:
    period = era.get("period") or ""
    if lang == "en":
        return period.replace(" — ", "–")
    return period.replace(" — ", "–")


def parse_birth_year(photographer: dict) -> int:
    years = photographer.get("years") or ""
    match = re.search(r"(\d{4})", years)
    if match:
        return int(match.group(1))
    return 9999


def sort_photographers(photographers: list[dict], lang: str) -> list[dict]:
    return sorted(
        photographers,
        key=lambda p: (
            parse_birth_year(p),
            (display_name(p, "en") or "").lower(),
            (display_name(p, "ja") or "").lower(),
            p.get("id") or "",
        ),
    )


def top_movements(photographers: list[dict], movements_meta: dict, lang: str, limit: int = 5) -> list[tuple[str, str]]:
    counts = Counter()
    for photographer in photographers:
        for movement in visible_movement_values(photographer):
            counts[movement] += 1
    items = []
    for movement, _count in counts.most_common(limit):
        label = localized_movement_name(movement, movements_meta, lang)
        items.append((label, movement))
    return items


def page_structured_data(title: str, description: str, canonical: str, lang: str, crumb_label: str) -> str:
    payload = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebPage",
                "@id": canonical,
                "url": canonical,
                "name": title,
                "headline": title,
                "description": description,
                "inLanguage": "en" if lang == "en" else "ja",
                "isPartOf": {
                    "@type": "WebSite",
                    "name": "Photo Coordinates" if lang == "en" else "写真の座標",
                    "url": f"{SITE}/en/" if lang == "en" else f"{SITE}/",
                },
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Photo Coordinates" if lang == "en" else "写真の座標", "item": f"{SITE}/en/" if lang == "en" else f"{SITE}/"},
                    {"@type": "ListItem", "position": 2, "name": crumb_label, "item": canonical},
                ],
            },
        ],
    }
    return json.dumps(payload, ensure_ascii=False, indent=2)


def alternate_links_html(canonical: str, lang: str, ja_href: str | None = None, en_href: str | None = None) -> str:
    ja_href = ja_href or (canonical.replace("/en/", "/") if lang == "en" else canonical)
    en_href = en_href or (canonical if lang == "en" else canonical.replace(f"{SITE}/", f"{SITE}/en/", 1))
    return "\n".join(
        [
            f'<link rel="alternate" hreflang="ja" href="{ja_href}">',
            f'<link rel="alternate" hreflang="en" href="{en_href}">',
            f'<link rel="alternate" hreflang="x-default" href="{ja_href}">',
        ]
    )


def render_redirect_page(*, from_url: str, to_url: str, label: str) -> str:
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="robots" content="noindex, follow">
<meta http-equiv="refresh" content="0; url={esc(to_url)}">
<link rel="canonical" href="{esc(to_url)}">
<title>{esc(label)} | Photo Coordinates</title>
</head>
<body>
<p><a href="{esc(to_url)}">Continue to {esc(label)}</a></p>
<script>window.location.replace({json.dumps(to_url)});</script>
</body>
</html>
"""


def clean_inline_text(text: str) -> str:
    value = re.sub(r"\s+", " ", (text or "").strip())
    return value


def sentence_summary(text: str, lang: str, limit: int = 160, max_sentences: int = 2) -> str:
    value = clean_inline_text(text)
    if not value:
        return ""
    if len(value) <= limit:
        return value

    if lang == "en":
        parts = re.findall(r"[^.!?]+[.!?]", value)
        if not parts:
            parts = [value]
        result = ""
        for part in parts[:max_sentences]:
            candidate = (result + " " + part.strip()).strip()
            if len(candidate) > limit and result:
                break
            result = candidate
        if result:
            return result
        cutoff = value.rfind(" ", 0, limit)
        return value[: cutoff if cutoff > 30 else limit].rstrip(" ,.;:") + "."

    parts = [part for part in re.split(r"(?<=。)", value) if part.strip()]
    result = ""
    for part in parts[:max_sentences]:
        candidate = result + part.strip()
        if len(candidate) > limit and result:
            break
        result = candidate
    if result:
        return result
    return value[:limit].rstrip("、。") + "。"


def short_block_text(text: str, lang: str, limit: int = 120) -> str:
    return sentence_summary(text, lang, limit=limit, max_sentences=2)


def strip_citation_markers(text: str) -> str:
    return re.sub(r"\*\d+", "", clean_inline_text(text or "")).strip()


def photographer_country_meta(photographer: dict, enrichments: dict, country_overrides: dict, lang: str) -> dict:
    enrichment = enrichments.get(photographer.get("id"), {})
    nationality = photographer_country_code(photographer, enrichments, country_overrides)
    meta = ensure_country_meta(nationality) or {}
    return {
        "nationality": nationality,
        "flag": enrichment.get("flag") or meta.get("flag") or country_flag(nationality),
        "label": country_label(nationality, lang) if nationality else ("Unknown" if lang == "en" else "不明"),
        "code": meta.get("ja_code") or nationality or ("—" if lang == "ja" else "—"),
    }


def localized_enrichment_value(photographer: dict, enrichments: dict, base_key: str, lang: str) -> str:
    enrichment = enrichments.get(photographer.get("id"), {})
    primary_key = f"{base_key}{'En' if lang == 'en' else 'Ja'}"
    fallback_key = f"{base_key}{'Ja' if lang == 'en' else 'En'}"
    return enrichment.get(primary_key) or enrichment.get(fallback_key) or ""


def localized_movement_name(movement: str, movements_meta: dict, lang: str) -> str:
    movement = canonical_movement_name(movement) or movement
    if lang == "en":
        return movements_meta.get(movement, {}).get("en") or MOVEMENT_NAME_OVERRIDES_EN.get(movement) or movement
    return movement


def photographer_tag_labels(photographer: dict, movements_meta: dict, enrichments: dict, lang: str, limit: int = 2) -> tuple[list[str], int]:
    values = [
        localized_movement_name(movement, movements_meta, lang)
        for movement in visible_movement_values(photographer, enrichments)
    ]
    return values[:limit], max(0, len(values) - limit)


def photographer_short_descriptor(photographer: dict, movements_meta: dict, enrichments: dict, era_lookup: dict, lang: str) -> str:
    descriptor = localized_enrichment_value(photographer, enrichments, "descriptor", lang)
    if descriptor:
        return descriptor
    movements, _more = photographer_tag_labels(photographer, movements_meta, enrichments, lang, 1)
    if movements:
        return movements[0]
    era = era_lookup.get(photographer.get("era")) or {}
    return era.get("titleEn") if lang == "en" else era.get("title") or ""


def first_essay_paragraph(text: str) -> str:
    blocks = [block.strip() for block in re.split(r"\n\s*\n", text or "") if block.strip()]
    heading_set = {
        "経歴",
        "表現解説",
        "批評と受容",
        "Biography",
        "Expression / method",
        "Criticism and reception",
    }
    for block in blocks:
        if block in heading_set:
            continue
        return block
    return ""


def photographer_short_lead(
    photographer: dict,
    essay_overrides: dict,
    movements_meta: dict,
    enrichments: dict,
    era_lookup: dict,
    lang: str,
    limit: int = 115,
) -> str:
    card_lead = CARD_LEAD_OVERRIDES.get(photographer.get("id") or "", {}).get(lang)
    if card_lead:
        return short_block_text(card_lead, lang, limit)
    override = essay_overrides.get(photographer.get("id"), {})
    if lang == "en":
        base = strip_citation_markers(override.get("leadEn") or first_essay_paragraph(override.get("textEn") or override.get("textJa") or ""))
    else:
        base = strip_citation_markers(override.get("leadJa") or first_essay_paragraph(override.get("textJa") or override.get("textEn") or ""))
    if base:
        return short_block_text(base, lang, limit)

    essay_fallback = first_essay_paragraph(
        (photographer.get("expression") or {}).get("textEn" if lang == "en" else "text")
        or (photographer.get("expression") or {}).get("text")
        or ""
    )
    if not essay_fallback:
        essay_fallback = first_essay_paragraph(
            (photographer.get("context") or {}).get("textEn" if lang == "en" else "text")
            or (photographer.get("context") or {}).get("text")
            or ""
        )
    essay_fallback = strip_citation_markers(essay_fallback)
    if essay_fallback:
        return short_block_text(essay_fallback, lang, limit)

    descriptor = photographer_short_descriptor(photographer, movements_meta, enrichments, era_lookup, lang)
    years = display_years(photographer, lang)
    if lang == "en":
        fallback = f"{display_name(photographer, lang)} can be followed here through {descriptor or 'the history of photography'}, related movements, and historical context."
    else:
        fallback = f"{display_name(photographer, lang)}を、{descriptor or '写真史'}の文脈からたどるための短い解説です。"
    if years and lang == "ja":
        fallback = f"{display_name(photographer, lang)}（{years}）を、{descriptor or '写真史'}の文脈からたどるための短い解説です。"
    return short_block_text(fallback, lang, limit)


def display_years(photographer: dict, lang: str) -> str:
    raw = YEAR_OVERRIDES.get(photographer.get("id") or "", photographer.get("years") or "").strip()
    if not raw:
        return ""
    if ACTIVITY_YEAR_RE.fullmatch(raw):
        return ""
    if lang == "en":
        value = raw.split(" / ", 1)[0].strip()
        value = value.replace("明治期", "Meiji period")
        value = value.replace("年代", "s")
        return value.replace("-", "–")
    return raw


def archive_list_overline_html(country_meta: dict, years: str) -> str:
    flag = country_meta.get("flag", "")
    code = country_meta.get("code", "")
    country_parts = []
    if flag:
        country_parts.append(f'<span class="archive-list-flag">{esc(flag)}</span>')
    if code:
        country_parts.append(f'<span class="archive-list-country-code">{esc(code)}</span>')
    country_html = (
        f'<span class="archive-list-country">{"".join(country_parts)}</span>'
        if country_parts else ""
    )
    years_html = f'<span class="archive-list-years">{esc(years)}</span>' if years else ""
    return f'<div class="archive-list-overline">{country_html}{years_html}</div>'


def movement_labels_for_text(photographers: list[dict], movements_meta: dict, lang: str, limit: int = 3) -> list[str]:
    return [label for label, _movement in top_movements(photographers, movements_meta, lang, limit)]


def join_labels(labels: list[str], lang: str) -> str:
    labels = [label for label in labels if label]
    if not labels:
        return ""
    if lang == "en":
        if len(labels) == 1:
            return labels[0]
        return ", ".join(labels[:-1]) + f", and {labels[-1]}"
    return "、".join(labels)


def join_node_list(items: list[dict], lang: str) -> list:
    if not items:
        return []
    nodes = []
    total = len(items)
    for index, item in enumerate(items):
        if index:
            if lang == "en":
                if total == 2:
                    nodes.append(" and ")
                elif index == total - 1:
                    nodes.append(", and ")
                else:
                    nodes.append(", ")
            else:
                nodes.append("、")
        nodes.append(item)
    return nodes


def is_trusted_source_url(url: str) -> bool:
    if not url:
        return False
    host = (urlparse(url).hostname or "").lower()
    host = host[4:] if host.startswith("www.") else host
    return any(host == trusted or host.endswith(f".{trusted}") for trusted in TRUSTED_SOURCE_HOSTS)


def photographer_source_records(photographer: dict) -> list[dict]:
    records = []
    for block in ("context", "expression"):
        citations = (photographer.get(block) or {}).get("citations") or []
        for citation in citations:
            records.append({
                "label": citation.get("name") or citation.get("label") or "",
                "url": citation.get("url") or "",
            })
    for link in photographer.get("links") or []:
        records.append({
            "label": link.get("label") or "",
            "url": link.get("url") or "",
        })
    return records


def photographer_has_trusted_source(photographer: dict) -> bool:
    return any(is_trusted_source_url(record.get("url") or "") for record in photographer_source_records(photographer))


def movement_index_in_photographer(photographer: dict, movement: str) -> int:
    values = photographer.get("movements") or []
    try:
        return values.index(movement)
    except ValueError:
        return 99


def featured_movement_photographers(people: list[dict], movement: str, limit: int = 4) -> list[dict]:
    ranked = sorted(
        people,
        key=lambda photographer: (
            movement_index_in_photographer(photographer, movement),
            0 if photographer_has_trusted_source(photographer) else 1,
            parse_birth_year(photographer),
            (display_name(photographer, "en") or "").lower(),
        ),
    )
    return ranked[:limit]


def strip_leading_name(text: str, name: str) -> str:
    value = (text or "").strip()
    if not value or not name:
        return value
    if value.startswith(name):
        return value[len(name):].lstrip()
    return value


def photographer_name_candidates(photographer: dict, lang: str) -> list[str]:
    candidates = []
    primary = display_name(photographer, lang)
    secondary = display_alt_name(photographer, lang)
    for value in (primary, secondary):
        if value and value not in candidates:
            candidates.append(value)
    if lang == "ja" and primary and "・" in primary:
        surname = primary.split("・")[-1].strip()
        if surname and surname not in candidates:
            candidates.append(surname)
    if lang == "en" and primary and " " in primary:
        surname = primary.split(" ")[-1].strip()
        if surname and surname not in candidates:
            candidates.append(surname)
    return candidates


def linked_photographer_lead_nodes(photographer: dict, lead: str, lang: str) -> list:
    text = clean_inline_text(lead)
    href = photographer_path(photographer, lang)
    for candidate in photographer_name_candidates(photographer, lang):
        index = text.find(candidate)
        if index >= 0:
            nodes = []
            if index > 0:
                nodes.append(text[:index])
            nodes.append({"text": candidate, "href": href})
            if index + len(candidate) < len(text):
                nodes.append(text[index + len(candidate):])
            return nodes
    separator = ": " if lang == "en" else "："
    return [{"text": display_name(photographer, lang), "href": href}, separator, text]


def related_movement_items(people: list[dict], current_movement: str, movements_meta: dict, lang: str, limit: int = 4) -> list[dict]:
    counts = Counter()
    for photographer in people:
        seen = set()
        for movement in visible_movement_values(photographer):
            if not movement or movement == current_movement or movement in seen:
                continue
            seen.add(movement)
            counts[movement] += 1
    items = []
    for movement, _count in counts.most_common(limit):
        items.append({
            "text": localized_movement_name(movement, movements_meta, lang),
            "href": movement_path(movement, lang, movements_meta),
        })
    return items


def movement_era_span_nodes(people: list[dict], eras: list[dict], lang: str) -> list:
    order_lookup = {era["id"]: index for index, era in enumerate(eras)}
    unique_ids = sorted(
        {
            photographer.get("era")
            for photographer in people
            if photographer.get("era") in order_lookup
        },
        key=lambda era_id: order_lookup[era_id],
    )
    if not unique_ids:
        return []
    first = next((era for era in eras if era["id"] == unique_ids[0]), None)
    if not first:
        return []
    first_node = {"text": era_short_label(first, lang), "href": era_path(first["id"], lang)}
    if len(unique_ids) == 1:
        return ["in ", first_node] if lang == "en" else [first_node, "に"]
    last = next((era for era in eras if era["id"] == unique_ids[-1]), None)
    if not last or last["id"] == first["id"]:
        return [first_node]
    last_node = {"text": era_short_label(last, lang), "href": era_path(last["id"], lang)}
    if lang == "en":
        return ["from ", first_node, " to ", last_node]
    return [first_node, "から", last_node, "にかけて"]


def movement_auto_sections(
    movement: str,
    movement_label: str,
    movement_desc: str,
    people: list[dict],
    eras: list[dict],
    lang: str,
    movements_meta: dict,
    enrichments: dict,
    country_overrides: dict,
    essay_overrides: dict,
    era_lookup: dict,
) -> list[dict]:
    timeframe_nodes = movement_era_span_nodes(people, eras, lang)
    related_nodes = related_movement_items(people, movement, movements_meta, lang, 4)
    featured = featured_movement_photographers(people, movement, 4)

    if lang == "en":
        sections = [
            {
                "heading": f"What Is {movement_label}?",
                "paragraphs": [
                    [movement_lead_text(movement_label, movement_desc, lang)],
                ],
            }
        ]
        history_paragraph = []
        if timeframe_nodes:
            history_paragraph = ["On this site, photographers connected to ", movement_label, " appear mainly "] + timeframe_nodes
            if related_nodes:
                history_paragraph += [", often overlapping with "] + join_node_list(related_nodes, lang) + ["."]
            else:
                history_paragraph += ["."]
        else:
            history_paragraph = [movement_label, " names a cluster of photographic practices whose meaning becomes clearer when read through the people, institutions, and nearby approaches around it."]
        sections.append(
            {
                "heading": "Where It Sits in the History of Photography",
                "paragraphs": [history_paragraph],
            }
        )
        photographer_paragraphs = []
        if featured:
            for photographer in featured:
                lead = photographer_short_lead(photographer, essay_overrides, movements_meta, enrichments, era_lookup, lang, 150)
                photographer_paragraphs.append(linked_photographer_lead_nodes(photographer, lead, lang))
            sections.append({"heading": "Photographers in View", "paragraphs": photographer_paragraphs})
        if related_nodes:
            sections.append(
                {
                    "heading": "Related Movements",
                    "paragraphs": [
                        [movement_label, " often overlaps with "] + join_node_list(related_nodes, lang) + [". Reading those pages together makes it easier to see where method, institution, or critical language begins to diverge."]
                    ],
                }
            )
        return sections

    sections = [
        {
            "heading": f"{movement_label}とは",
            "paragraphs": [
                [movement_lead_text(movement_label, movement_desc, lang)],
            ],
        }
    ]
    history_paragraph = []
    if timeframe_nodes:
        history_paragraph = ["このページに集めた作家は"] + timeframe_nodes
        if related_nodes:
            history_paragraph += ["現れ、"] + join_node_list(related_nodes, lang) + ["と重なりながら展開しています。"]
        else:
            history_paragraph += ["現れています。"]
    else:
        history_paragraph = [movement_label, "は、単独の流派名としてよりも、写真家・媒体・批評語の結び目として読むと輪郭が見えやすい表現です。"]
    sections.append(
        {
            "heading": "写真史の中での位置",
            "paragraphs": [history_paragraph],
        }
    )
    if featured:
        photographer_paragraphs = []
        for photographer in featured:
            lead = photographer_short_lead(photographer, essay_overrides, movements_meta, enrichments, era_lookup, lang, 140)
            photographer_paragraphs.append(linked_photographer_lead_nodes(photographer, lead, lang))
        sections.append({"heading": "関わりの深い写真家", "paragraphs": photographer_paragraphs})
    if related_nodes:
        sections.append(
            {
                "heading": "関連する表現",
                "paragraphs": [
                    [movement_label, "は、"] + join_node_list(related_nodes, lang) + ["と並べて読むと、方法や制度の違いだけでなく、同じ対象が別の写真言語へどう変換されたかも見えやすくなります。"]
                ],
            }
        )
    return sections


def movement_source_links(custom_sources: list[dict], featured: list[dict], fallback_people: list[dict], limit: int = 5) -> list[dict]:
    items = []
    seen = set()
    for record in custom_sources:
        url = record.get("url") or ""
        label = record.get("label") or ""
        if not url or not label or url in seen:
            continue
        seen.add(url)
        items.append({"id": record.get("id") or url, "label": label, "url": url})
        if len(items) >= limit:
            return items
    for photographer in featured + fallback_people:
        for record in photographer_source_records(photographer):
            url = record.get("url") or ""
            label = record.get("label") or ""
            if not url or not label or url in seen or not is_trusted_source_url(url):
                continue
            seen.add(url)
            items.append({"id": record.get("id") or url, "label": label, "url": url})
            if len(items) >= limit:
                return items
    return items


def movement_support_sections(
    movement: str,
    people: list[dict],
    eras: list[dict],
    lang: str,
    movements_meta: dict,
    enrichments: dict,
    country_overrides: dict,
    essay_overrides: dict,
    era_lookup: dict,
) -> list[dict]:
    timeframe_nodes = movement_era_span_nodes(people, eras, lang)
    related_nodes = related_movement_items(people, movement, movements_meta, lang, 4)
    featured = featured_movement_photographers(people, movement, 4)
    featured_name_nodes = [
        {"text": display_name(photographer, lang), "href": photographer_path(photographer, lang)}
        for photographer in featured[:3]
    ]
    sections = []
    if timeframe_nodes:
        if lang == "en":
            history_paragraph = ["Photographers associated with ", localized_movement_name(movement, movements_meta, "en"), " appear mainly "] + timeframe_nodes + [". The term matters most when read through the institutions, publications, and neighboring approaches that made it visible."]
        else:
            history_paragraph = [localized_movement_name(movement, movements_meta, "ja"), "に結びつく写真家は"] + timeframe_nodes + ["に多く現れます。単独の様式名として固定するより、その時代にどの制度や媒体と結びついていたかを見ることで輪郭がはっきりします。"]
        sections.append({
            "heading": "Where It Sits in History" if lang == "en" else "写真史の中での位置",
            "paragraphs": [history_paragraph],
        })
    if featured:
        photographer_paragraphs = []
        for photographer in featured:
            lead = photographer_short_lead(photographer, essay_overrides, movements_meta, enrichments, era_lookup, lang, 280 if lang == "en" else 380)
            photographer_paragraphs.append(linked_photographer_lead_nodes(photographer, lead, lang))
        sections.append({
            "heading": "Photographers in View" if lang == "en" else "関わりの深い写真家",
            "paragraphs": photographer_paragraphs,
        })
    if related_nodes:
        if lang == "en":
            paragraphs = [
                [localized_movement_name(movement, movements_meta, "en"), " can also be read alongside "] + join_node_list(related_nodes, "en") + [". The overlap is not a matter of labels alone: it shows where debates about medium, publication, exhibition, politics, or everyday life begin to diverge."]
            ]
        else:
            paragraphs = [
                [localized_movement_name(movement, movements_meta, "ja"), "は、"] + join_node_list(related_nodes, "ja") + ["とあわせて見ると、制度、媒体、主題、批評語のどこで境界が引かれてきたのかが見えやすくなります。似た対象を扱っていても、どこに価値を置くかで写真の言葉は大きく変わります。"]
            ]
        sections.append({
            "heading": "Related Movements" if lang == "en" else "関連する表現",
            "paragraphs": paragraphs,
        })
    if related_nodes and featured_name_nodes:
        if lang == "en":
            debate_paragraphs = [
                [localized_movement_name(movement, movements_meta, "en"), " never stayed fully still as a category. Once "] + join_node_list(related_nodes, "en") + [" entered the conversation, the same subjects and methods could be described with different critical vocabularies, so the term has to be read historically rather than as a sealed style label."],
                ["Comparing the work of "] + join_node_list(featured_name_nodes, "en") + [" makes that internal spread visible. The shared label matters, but so do the differences in medium, sequencing, politics, and exhibition context that keep the category from collapsing into a single look."],
            ]
        else:
            debate_paragraphs = [
                [localized_movement_name(movement, movements_meta, "ja"), "という呼び名は歴史の中で固定していたわけではありません。"] + join_node_list(related_nodes, "ja") + ["が現れると、同じ主題や方法でも別の批評語で読み替えられるようになり、この語の境界もたびたび引き直されてきました。"],
                ["実際に"] + join_node_list(featured_name_nodes, "ja") + ["を比べると、同じラベルの内部でも、媒体、連作の組み方、政治的態度、展示形式の違いが大きいことが分かります。したがってこのページは統一様式の一覧というより、共通語がどこで成立し、どこで崩れるかを確かめるための見取り図になります。"],
            ]
        sections.append({
            "heading": "Debates and Afterlives" if lang == "en" else "受容と読み替え",
            "paragraphs": debate_paragraphs,
        })
    return sections


def era_lead_text(era: dict, short: str, people: list[dict], movements_meta: dict, lang: str) -> str:
    title = (era.get("titleEn") if lang == "en" else era.get("title")) or short
    movement_text = join_labels(movement_labels_for_text(people, movements_meta, lang, 3), lang)
    if lang == "en":
        if movement_text:
            return f"{short} was shaped by {title}, a context in which photographic institutions and expression changed significantly. This era page organizes photographers, movements, and historical background so readers can trace how {movement_text} emerged within a wider history of photography. Use it as a chronological entry point from individual photographers to related countries, visual languages, and source-backed historical context."
        return f"{short} was shaped by {title}, a context in which photographic institutions and expression changed significantly. This era page organizes photographers and historical background so readers can trace how photographic practices changed over time. Use it as a chronological entry point from individual photographers to related countries, movements, and source-backed historical context."
    if movement_text:
        return f"{short}は、{title}を背景に、写真の制度や表現が大きく動いた時代です。このページでは、{movement_text}などの表現を手がかりに、この時代の写真家と写真史の流れをたどります。"
    return f"{short}は、{title}を背景に、写真の制度や表現が大きく動いた時代です。このページでは、この時代の写真家を時代背景や写真表現の変化とあわせてたどります。"


def english_country_phrase(country: str) -> str:
    if country in {"United States", "United Kingdom"}:
        return f"the {country}"
    return country


def country_lead_text(country: str, people: list[dict], movements_meta: dict, lang: str) -> str:
    movement_text = join_labels(movement_labels_for_text(people, movements_meta, lang, 3), lang)
    if lang == "en":
        country_text = english_country_phrase(country)
        if movement_text:
            return f"This country page gathers photographers connected to {country_text} and traces how their work relates to {movement_text} within the history of photography. It is designed as a country-based entry point, linking individual photographers to eras, movements, and nearby figures rather than treating national photography as a closed category."
        return f"This country page gathers photographers connected to {country_text} and places them within the wider history of photography. It is designed as a country-based entry point, linking individual photographers to eras, movements, and nearby figures rather than treating national photography as a closed category."
    if movement_text:
        return f"{country}に関わる写真家を、{movement_text}などの表現とともにたどるページです。写真史の流れの中で、各作家がどの時代や運動と結びつくのかを見渡せます。"
    return f"{country}に関わる写真家を、写真史の流れの中でたどるページです。各作家がどの時代や運動と結びつくのかを見渡せます。"


def lower_initial(text: str) -> str:
    if not text:
        return text
    return text[0].lower() + text[1:]


def natural_japanese_definition(summary: str) -> str:
    value = (summary or "").strip()
    if not value:
        return ""
    body = value.rstrip("。")
    nominal_endings = (
        "運動",
        "技術",
        "技法",
        "写真",
        "写真誌",
        "思想誌",
        "概念",
        "潮流",
        "表現",
        "記録",
        "実践",
        "流れ",
        "媒体",
        "学校",
        "学派",
        "分類",
        "カテゴリー",
        "プロジェクト",
    )
    if body.endswith(nominal_endings):
        return f"{body}です。"
    return f"{body}。"


def movement_lead_text(movement_label: str, movement_desc: str, lang: str) -> str:
    summary = sentence_summary(movement_desc, lang, limit=170 if lang == "en" else 100, max_sentences=1)
    if lang == "en":
        if summary:
            summary_body = lower_initial(summary.rstrip(".!?"))
            return f"{movement_label} refers to {summary_body}."
        return f"{movement_label} refers to a photographic category whose meaning becomes clearer when read through specific works, institutions, and neighboring movements."
    if summary:
        return f"{movement_label}は、{natural_japanese_definition(summary)}"
    return f"{movement_label}は、写真史の中で特定の作家や媒体、制度、批評語と結びついて使われてきた表現です。"


def clean_context_intro(text: str, lang: str) -> str:
    value = (text or "").strip()
    if lang == "en":
        value = re.sub(r"^(Movement|Expression)\s*[:：\-]\s*", "", value, flags=re.IGNORECASE)
        value = re.sub(r"^(Movement|Expression)\s+", "", value, flags=re.IGNORECASE)
    else:
        value = re.sub(r"^表現\s*[:：\-]\s*", "", value)
        value = re.sub(r"^表現\s+", "", value)
    return value.strip()


def taxonomy_page_title(page_kind: str, label: str, lang: str, era_title: str = "") -> str:
    if lang != "en":
        if page_kind == "movement":
            subject = movement_title_subject(label)
            return f"{label}｜{subject}｜写真の座標"
        if page_kind == "country":
            return f"{label}の写真史｜写真家と表現の流れ｜写真の座標"
        return f"{label}の写真史｜写真家・運動・時代背景｜写真の座標"
    if page_kind == "era":
        return f"{label} Photo History | Photographers, Movements, and Context | Photo Coordinates"
    if page_kind == "country":
        return f"{label} Photo History | Photographers and Visual Culture | Photo Coordinates"
    return f"{label} | Meaning in Photography History | Photo Coordinates"


def taxonomy_meta_description(page_kind: str, label: str, lang: str, era_title: str = "", movement_meta: dict | None = None, movement_desc: str = "") -> str:
    movement_meta = movement_meta or {}
    if lang != "en":
        if page_kind == "movement":
            return f"美術館・アーカイブ資料を手がかりに、{label}の成立背景、代表作家、表現の特徴、写真史上の意味を読み解く写真史解説。"
        if page_kind == "country":
            return f"美術館・アーカイブ資料を手がかりに、{label}の写真史を、代表的な写真家・運動・時代背景の関係から整理します。"
        return f"美術館・アーカイブ資料を手がかりに、{label}の写真史を、写真家・運動・社会背景・表現の変化から整理します。"
    if page_kind == "era":
        return f"Using museum, archive, and specialist sources, this page organizes {label} photo history through photographers, movements, social context, and changes in visual expression."
    if page_kind == "country":
        return f"Using museum, archive, and specialist sources, this page organizes the photo history of {label} through photographers, movements, and historical context."
    return f"Using museum, archive, and specialist sources, this page examines {label} through its origins, key photographers, visual methods, and meaning in photography history."


def movement_title_subject(label: str) -> str:
    subjects = {
        "ストレート写真": "近代写真と写真の自律性",
        "社会ドキュメンタリー": "写真と社会的証言",
        "ピクトリアリズム": "絵画性と写真表現",
        "フォトジャーナリズム": "報道写真と社会的証言",
        "ドキュメンタリー": "記録と写真表現",
        "モダニズム": "近代視覚と写真表現",
        "写真分離派": "近代写真と芸術写真",
        "新即物主義": "客観性と事物の表現",
        "新しいヴィジョン": "近代視覚と実験",
        "バウハウス": "デザイン教育と写真表現",
        "シュルレアリスム": "無意識と写真表現",
        "レイオグラフ": "カメラレス写真と実験",
        "リアリズム写真": "現実記録と写真表現",
        "FSA写真": "大恐慌と社会記録",
        "決定的瞬間": "瞬間と構図の写真論",
        "ストリート写真": "都市観察とスナップショット",
        "プロヴォーク": "戦後日本写真と視覚言語",
        "私写真": "私性と写真表現",
        "ニューカラー": "色彩と日常風景",
        "カラー写真": "色彩表現と写真史",
        "大判カラー写真": "風景と現代写真",
        "デュッセルドルフ派": "タイポロジーと現代写真",
        "タイポロジー写真": "分類と反復の表現",
        "コンセプチュアルアート": "概念と写真表現",
        "ピクチャーズ世代": "イメージ批評とポストモダン",
        "ステージド写真": "演出と写真表現",
        "フェミニズム写真": "ジェンダー表象と批評",
        "シネマトグラフィック写真": "映画的構成と写真表現",
        "自然主義写真": "自然観察と写真表現",
        "ヴォルテクシズム": "前衛芸術と写真表現",
        "ダダ": "前衛芸術と写真表現",
    }
    return subjects.get(label, "写真史上の意味")


def era_context_html(era: dict, lang: str) -> str:
    world_text = short_block_text(
        (era.get("worldEvents") or {}).get("textEn" if lang == "en" else "text") or (era.get("worldEvents") or {}).get("text") or "",
        lang,
        260 if lang == "en" else 130,
    )
    photo_text = short_block_text(
        (era.get("photoContext") or {}).get("textEn" if lang == "en" else "text") or (era.get("photoContext") or {}).get("text") or "",
        lang,
        260 if lang == "en" else 130,
    )
    blocks = [
        f'''          <div class="context-block">
            <div class="context-text">{esc(text)}</div>
          </div>'''
        for text in (world_text, photo_text)
        if text
    ]
    if not blocks:
        return ""
    return f'''<section class="section taxonomy-context">
        <h2>{"Context" if lang == "en" else "この時代の背景"}</h2>
        <div class="context-grid">
{chr(10).join(blocks)}
        </div>
      </section>'''


def merge_movement_meta(base: dict, extra: dict) -> dict:
    merged = {key: dict(value) if isinstance(value, dict) else value for key, value in (base or {}).items()}
    for key, value in (extra or {}).items():
        if isinstance(value, dict) and isinstance(merged.get(key), dict):
            merged[key].update(value)
        else:
            merged[key] = value
    return merged


def first_sentence(text: str, lang: str) -> str:
    value = strip_inline_link_tokens(text).strip()
    if not value:
        return ""
    if lang == "en":
        match = re.search(r".*?[.!?](?:\s|$)", value)
        return match.group(0).strip() if match else value
    match = re.search(r".*?。", value)
    return match.group(0).strip() if match else value


def extend_movement_lead(lead: str, sections: list[dict], lang: str) -> str:
    return lead


def movement_section_bucket_ja(heading: str, index: int) -> str:
    label = (heading or "").strip()
    if label == "関わりの深い写真家":
        return "photographers"
    if label == "関連する表現":
        return "related"
    if label in {"受容と読み替え", "批判とその後", "批判と継承"}:
        return "after"
    if label == "写真史の中での位置":
        return "impact"
    if any(keyword in label for keyword in ("どこから", "どんな状況", "記録の制度", "成立背景")):
        return "background"
    if any(keyword in label for keyword in ("技法と制度", "視覚の方法", "方法と媒体", "イメージの扱い方", "色とスケールの使い方", "制度と流通", "写真家と写真集", "何を目指したのか")):
        return "aims"
    if any(keyword in label for keyword in ("写真史で何を変えたか", "展開の場", "なぜ受容が遅れたのか", "教育とその外部", "印刷媒体としての写真", "アーカイブと権力")):
        return "impact"
    if "批判" in label or "その後" in label or "継承" in label:
        return "after"
    if index <= 0:
        return "background"
    if index == 1:
        return "aims"
    if index == 2:
        return "impact"
    return "after"


def standardize_movement_sections_ja(movement_label: str, lead: str, sections: list[dict]) -> list[dict]:
    buckets = {
        "definition": [lead],
        "background": [],
        "aims": [],
        "impact": [],
        "after": [],
        "photographers": [],
        "related": [],
    }
    for index, section in enumerate(sections):
        bucket = movement_section_bucket_ja(section.get("heading") or "", index)
        buckets[bucket].extend(section.get("paragraphs") or [])

    ordered = [
        (f"{movement_label}とは", buckets["definition"]),
        ("成立背景", buckets["background"]),
        ("何を目指したのか", buckets["aims"]),
        ("写真史で何を変えたか", buckets["impact"]),
        ("批判・限界・その後", buckets["after"]),
        ("代表的な写真家", buckets["photographers"]),
        ("関連する表現", buckets["related"]),
    ]

    normalized = []
    for heading, paragraphs in ordered:
        filtered = [paragraph for paragraph in paragraphs if paragraph]
        if not filtered and heading == f"{movement_label}とは":
            filtered = [lead]
        normalized.append({"heading": heading, "paragraphs": filtered})
    return normalized


def movement_meta_description_ja(
    label: str,
    lead: str,
    movement_desc: str,
    featured_people: list[dict],
) -> str:
    base = strip_inline_link_tokens(lead or movement_desc)
    base = re.sub(rf"^{re.escape(label)}は[、，]?", "", base).strip()
    base = re.sub(r"(です|ます|でした|でしょう|になります)(。|、|$)", lambda m: {"です": "である", "ます": "る", "でした": "だった", "でしょう": "だろう", "になります": "になる"}[m.group(1)] + m.group(2), base)
    names = [display_name(photographer, "ja") for photographer in featured_people[:2] if display_name(photographer, "ja")]
    name_text = "、".join(names)
    for limit in (96, 88, 80, 72):
        summary = sentence_summary(base, "ja", limit=limit, max_sentences=2).rstrip("。")
        candidate = f"{label}は、{summary}。"
        if name_text and len(candidate) < 105:
            candidate = candidate.rstrip("。") + f"。{name_text}らの実践と写真史上の位置づけを扱う。"
        if 90 <= len(candidate) <= 130:
            return candidate
    candidate = f"{label}は、{sentence_summary(base, 'ja', limit=110, max_sentences=2).rstrip('。')}。"
    return candidate[:129].rstrip("、。") + "。"


def movement_sections_plain_text(sections: list[dict], lang: str, movements_meta: dict) -> str:
    chunks = []
    for section in sections:
        for paragraph in section.get("paragraphs") or []:
            nodes, _cite_keys, _no_cite = paragraph_payload(paragraph, lang, movements_meta)
            text = render_inline_nodes(nodes, lang, movements_meta)
            text = re.sub(r"<[^>]+>", "", text)
            text = html.unescape(text).strip()
            if text:
                chunks.append(text)
    return clean_inline_text(" ".join(chunks))


def ensure_minimum_movement_body_ja(
    movement: str,
    movement_label: str,
    sections: list[dict],
    people: list[dict],
    eras: list[dict],
    movements_meta: dict,
) -> list[dict]:
    if len(movement_sections_plain_text(sections, "ja", movements_meta)) >= 2000:
        return sections

    timeframe_nodes = movement_era_span_nodes(people, eras, "ja")
    related_nodes = related_movement_items(people, movement, movements_meta, "ja", 4)
    if related_nodes:
        extra_nodes = [movement_label, "は"]
        if timeframe_nodes:
            extra_nodes += timeframe_nodes
        extra_nodes += ["に広がった議論として見ると、"] + join_node_list(related_nodes, "ja") + ["とのあいだで批評語や制度の使われ方がどう変わったかも見えやすくなります。雑誌、展覧会、教育、出版のどこで機能したのかをたどることが、この表現の厚みを測る手がかりになります。"]
    else:
        extra_nodes = [movement_label, "は"]
        if timeframe_nodes:
            extra_nodes += timeframe_nodes
        extra_nodes += ["に広がった表現として読むことで、作品の見た目だけでなく、雑誌、展覧会、教育、出版のどこで機能したのかという制度面の変化も追いやすくなります。"]

    for section in sections:
        if section.get("heading") == "関連する表現":
            section.setdefault("paragraphs", []).append(extra_nodes)
            break
    else:
        sections.append({"heading": "関連する表現", "paragraphs": [extra_nodes]})
    return sections


def render_taxonomy_page(*, lang: str, page_kind: str, title: str, keywordline: str, canonical: str, description: str, lead: str, home_href: str, controls_html: str, hero_groups_html: str, context_html: str, list_title: str, list_html: str, directory_nav_html: str, movements_meta: dict | None = None, ja_href: str | None = None, en_href: str | None = None) -> str:
    kind_label = "Movement" if page_kind == "movement" else ("Country" if page_kind == "country" else "Era")
    label = f"Photo Coordinates / {kind_label}"
    structured = page_structured_data(title, description, canonical, lang, title.split("｜")[0].split("|")[0].strip())
    ja_href = ja_href or (canonical.replace("/en/", "/") if lang == "en" else canonical)
    en_href = en_href or (canonical if lang == "en" else canonical.replace(f"{SITE}/", f"{SITE}/en/", 1))
    footer_line1 = "This site gathers and organizes information from publicly available web sources with AI assistance." if lang == "en" else "本サイトの情報はAIによってウェブ上の資料から収集・整理されたもの。"
    footer_line2 = "Sources are listed where possible, but errors or outdated details may remain." if lang == "en" else "各記述には出典を明記しているが、誤りが含まれる可能性がある。"
    footer_line3 = "Please feel free to get in touch if you notice corrections or additions." if lang == "en" else "情報の訂正・追加は随時受け付けている。"
    privacy_label = "Privacy Policy" if lang == "en" else "プライバシーポリシー"
    privacy_href = "/en/privacy-policy.html" if lang == "en" else "/privacy-policy.html"
    footer_extra = f'<div class="footer-secondary">{esc(footer_line3)}</div>' if page_kind == "era" else ""
    return f"""<!DOCTYPE html>
<html lang="{'en' if lang == 'en' else 'ja'}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<link rel="canonical" href="{canonical}">
{alternate_links_html(canonical, lang, ja_href, en_href)}
<meta property="og:type" content="article">
<meta property="og:site_name" content="{'Photo Coordinates' if lang == 'en' else '写真の座標'}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{OGP_IMAGE_URL}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{'Photo Coordinates' if lang == 'en' else '写真の座標'}">
<meta name="twitter:image" content="{OGP_IMAGE_URL}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(description)}">
<script type="application/ld+json">
{structured}
</script>
<script async src="https://www.googletagmanager.com/gtag/js?id={GA_ID}"></script>
<script>
window.dataLayer = window.dataLayer || [];
function gtag(){{dataLayer.push(arguments);}}
gtag('js', new Date());
gtag('config', '{GA_ID}');
</script>
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@300;400;500;700&family=DM+Mono:wght@300;400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{'../../styles/taxonomy-page.css' if lang == 'en' else '../styles/taxonomy-page.css'}?v={ASSET_VERSION}">
</head>
<body>
  <header class="page-header" data-nosnippet>
    <div class="container">
      <div class="header-top">
        <div class="header-label">{label}</div>
      </div>
      <div class="site-brand-title"><a class="site-brand-title-link" href="{home_href}"><em>{'Photo Coordinates' if lang == 'en' else '写真の座標'}</em></a></div>
      <p class="header-keywordline">{keywordline}</p>
    </div>
  </header>
  <nav class="tab-nav" data-nosnippet>
    <div class="tab-nav-inner">
      <div class="page-top-links top-links">
        <div class="tab-nav-selects">
          {controls_html}
        </div>
      </div>
      <div class="lang-toggle tab-lang-toggle" aria-label="Language switch">
        <a class="lang-btn{' active' if lang == 'ja' else ''}" href="{ja_href}">Japanese</a>
        <a class="lang-btn{' active' if lang == 'en' else ''}" href="{en_href}">English</a>
      </div>
    </div>
  </nav>
  <div class="page-shell">
    <div class="hero">
      <h1 class="title">{esc(title.split('｜')[0].split('|')[0].strip())}</h1>
      <p class="lead">{render_inline_nodes(lead, lang, movements_meta)}</p>
      <div class="hero-meta">{hero_groups_html}</div>
    </div>
    <div class="section-grid">
      {context_html}
      <section class="section">
        <h2>{esc(list_title)}</h2>
        <div class="archive-list-shell">{list_html}</div>
      </section>
    </div>
    {directory_nav_html}
    <footer class="site-footer" data-nosnippet>
      <div data-nosnippet>{esc(footer_line1)}</div>
      <div class="footer-secondary" data-nosnippet>{esc(footer_line2)}</div>
      {footer_extra.replace('<div class="footer-secondary">', '<div class="footer-secondary" data-nosnippet>') if footer_extra else ""}
      <div class="footer-links"><a href="{privacy_href}">{privacy_label}</a></div>
    </footer>
  </div>
  <script src="{'../../scripts/global-search.js' if lang == 'en' else '../scripts/global-search.js'}?v={GLOBAL_SEARCH_VERSION}"></script>
</body>
</html>
"""
def render_archive_like_list(
    photographers: list[dict],
    lang: str,
    era_lookup: dict,
    movements_meta: dict,
    enrichments: dict,
    country_overrides: dict,
    essay_overrides: dict,
) -> str:
    if not photographers:
        return f'<div class="taxonomy-empty">{"Photographers will be added soon." if lang == "en" else "写真家は順次追加します。"}</div>'

    items = []
    for photographer in photographers:
        country_meta = photographer_country_meta(photographer, enrichments, country_overrides, lang)
        tags, more_count = photographer_tag_labels(photographer, movements_meta, enrichments, lang, 2)
        lead = photographer_short_lead(photographer, essay_overrides, movements_meta, enrichments, era_lookup, lang, 115)
        if lang == "ja":
            lead = lead.replace("写真家です。", "写真家である。")
        descriptor = photographer_short_descriptor(photographer, movements_meta, enrichments, era_lookup, lang)
        years = display_years(photographer, lang)
        overline_html = archive_list_overline_html(country_meta, years)
        tags_html = "".join(f'<span class="archive-list-tag">{esc(tag)}</span>' for tag in tags)
        if more_count:
            tags_html += f'<span class="archive-list-tag archive-list-tag-more">+{more_count}</span>'
        detail_label = "Read details" if lang == "en" else "詳細を読む"
        coordinate_label = "View in Coordinates" if lang == "en" else "座標で見る"
        coordinate_href = f"/{'en/' if lang == 'en' else ''}?focus=photographer%3A{quote(str(photographer.get('id') or ''))}&photographer={quote(str(photographer.get('id') or ''))}"
        descriptor_html = f'<div class="archive-list-descriptor">{esc(descriptor)}</div>' if descriptor else ""
        sub_name = display_alt_name(photographer, lang) if lang == "ja" else ""
        alt_html = f'\n        <div class="archive-list-alt">{esc(sub_name)}</div>' if sub_name else ""
        items.append(
            f'''<details class="archive-list-card">
  <summary class="archive-list-summary">
    {overline_html}
    <div class="archive-list-heading">
      <div class="archive-list-name-wrap">
        <div class="archive-list-name">{esc(display_name(photographer, lang))}</div>{alt_html}
      </div>
      <div class="archive-list-chevron" aria-hidden="true">+</div>
    </div>
    {descriptor_html}
    <div class="archive-list-tags">{tags_html}</div>
  </summary>
  <div class="archive-list-body">
    <p class="archive-list-lead">{esc(lead)}</p>
    <a class="archive-list-link" href="{photographer_path(photographer, lang)}" data-nosnippet>{detail_label}</a>
    <a class="archive-list-link" href="{coordinate_href}" data-nosnippet>{coordinate_label}</a>
  </div>
</details>'''
        )
    return f'<div class="archive-list">{"".join(items)}</div>'


def render_movement_cards(photographers: list[dict], movements_meta: dict, lang: str) -> str:
    cards = []
    for label, original in top_movements(photographers, movements_meta, lang, 5):
        cards.append(f'<a class="tag-card" href="{movement_path(original, lang, movements_meta)}">{esc(label)}</a>')
    return "".join(cards) or f'<p>{"Related movements coming soon." if lang == "en" else "関連する運動は準備中です。"}</p>'


def render_related_movement_dropdown(photographers: list[dict], movements_meta: dict, lang: str) -> str:
    label = "Related movements" if lang == "en" else "関連する運動"
    options = [f'<option value="" selected>{esc(label)}</option>']
    for movement_label, original in top_movements(photographers, movements_meta, lang, 8):
        options.append(f'<option value="{movement_path(original, lang, movements_meta)}">{esc(movement_label)}</option>')
    return (
        f'<span class="select-wrap taxonomy-inline-select">'
        f'<select class="tax-select" aria-label="{label}" onchange="if(this.value) window.location.href=this.value">{"".join(options)}</select>'
        f'</span>'
    )


def render_country_select(all_nationalities: list[str], current: str | None, lang: str, placeholder_label: str | None = None) -> str:
    label = "Browse countries" if lang == "en" else "国別でみる"
    options = []
    if placeholder_label:
        options.append(f'<option value="" selected>{esc(placeholder_label)}</option>')
    for nationality in all_nationalities:
        selected = ' selected' if placeholder_label is None and nationality == current else ''
        options.append(f'<option value="{country_path(nationality, lang)}"{selected}>{esc(country_label(nationality, lang))}</option>')
    return f'<span class="select-wrap"><select class="tax-select filter-select nav-select" aria-label="{label}" onchange="if(this.value) window.location.href=this.value">{ "".join(options) }</select></span>'


def render_era_select(eras: list[dict], current_id: str | None, lang: str, placeholder_label: str | None = None) -> str:
    label = "Browse eras" if lang == "en" else "年代別で見る"
    options = []
    if placeholder_label:
        options.append(f'<option value="" selected>{esc(placeholder_label)}</option>')
    archive_href = "/en/archive.html#tab-era" if lang == "en" else "/archive.html#tab-era"
    archive_label = "Browse by Era" if lang == "en" else "年代順で見る"
    options.append(f'<option value="{archive_href}">{esc(archive_label)}</option>')
    for era in eras:
        selected = ' selected' if placeholder_label is None and era["id"] == current_id else ''
        options.append(f'<option value="{era_path(era["id"], lang)}"{selected}>{esc(era_short_label(era, lang))}</option>')
    return f'<span class="select-wrap"><select class="tax-select filter-select nav-select" aria-label="{label}" onchange="if(this.value) window.location.href=this.value">{ "".join(options) }</select></span>'


def render_movement_select(movements: list[str], current: str | None, movements_meta: dict, lang: str, placeholder_label: str | None = None) -> str:
    label = "Browse movements" if lang == "en" else "表現からみる"
    options = []
    if placeholder_label:
        options.append(f'<option value="" selected>{esc(placeholder_label)}</option>')
    for movement in movements:
        movement_label = localized_movement_name(movement, movements_meta, lang)
        selected = ' selected' if placeholder_label is None and movement == current else ''
        options.append(f'<option value="{movement_path(movement, lang, movements_meta)}"{selected}>{esc(movement_label)}</option>')
    return f'<span class="select-wrap"><select class="tax-select filter-select nav-select" aria-label="{label}" onchange="if(this.value) window.location.href=this.value">{ "".join(options) }</select></span>'


def render_site_directory_nav(
    photographers: list[dict],
    eras: list[dict],
    all_nationalities: list[str],
    lang: str,
) -> str:
    labels = {
        "ja": {
            "nav": "サイト内リンク",
            "eras": "年代一覧",
            "countries": "国一覧",
            "photographers": "代表写真家一覧",
        },
        "en": {
            "nav": "Site links",
            "eras": "Era index",
            "countries": "Country index",
            "photographers": "Featured photographers",
        },
    }[lang]
    photographer_lookup = {photographer["id"]: photographer for photographer in photographers}
    featured_links = []
    for photographer_id in FEATURED_PHOTOGRAPHER_IDS:
        photographer = photographer_lookup.get(photographer_id)
        if photographer:
            featured_links.append(
                f'<a href="{photographer_path(photographer, lang)}">{esc(display_name(photographer, lang))}</a>'
            )
    era_links = [
        f'<a href="{era_path(era["id"], lang)}">{esc(era_short_label(era, lang))}</a>'
        for era in eras
    ]
    country_links = [
        f'<a href="{country_path(nationality, lang)}">{esc(country_label(nationality, lang))}</a>'
        for nationality in all_nationalities
    ]
    return f"""
      <nav class="site-directory-links" aria-label="{esc(labels['nav'])}" data-nosnippet>
        <div class="site-directory-group">
          <div class="site-directory-label">{esc(labels['eras'])}</div>
          <div class="site-directory-items">{''.join(era_links)}</div>
        </div>
        <div class="site-directory-group">
          <div class="site-directory-label">{esc(labels['countries'])}</div>
          <div class="site-directory-items">{''.join(country_links)}</div>
        </div>
        <div class="site-directory-group">
          <div class="site-directory-label">{esc(labels['photographers'])}</div>
          <div class="site-directory-items">{''.join(featured_links)}</div>
        </div>
      </nav>"""


def _refuse_overwrite():
    """旧デザインの生成器。main() は年代・運動・国別の約260ページを上書きするので既定で拒否する。

    COUNTRY_BASE_META を link_country_keywords.py が import しているため、ファイルは残す
    （import だけならこのガードは動かない）。
    """
    if os.environ.get("ALLOW_LEGACY_TAXONOMY_GENERATOR") == "1":
        return
    print("🛑 REFUSED: 旧デザインの生成器です。年代・運動・国別の約260ページを巻き戻します。\n"
          "  → 年代・運動ページは HTML 自身が正本（直接編集する）。国別は generate_country_pages(_en).py を使う。\n"
          "  → 解除は使い捨ての複製の中だけ: ALLOW_LEGACY_TAXONOMY_GENERATOR=1", file=sys.stderr)
    raise SystemExit(1)


def main():
    _refuse_overwrite()
    photographers = eval_js([
        "data/photographers.js",
        "data/photographers-manual-additions.js",
        "data/photographers-supplement.js",
    ], "PHOTOGRAPHERS")
    photographers = [p for p in photographers if p["id"] not in NON_PHOTOGRAPHER_IDS]
    movements_meta = eval_js(["data/movements.js"], "MOVEMENTS_META")
    movement_page_content = eval_js(["data/movement-page-content.js"], "window.MOVEMENT_PAGE_CONTENT || MOVEMENT_PAGE_CONTENT || {}")
    movements_meta = merge_movement_meta(movements_meta, movement_page_content)
    movement_taxonomy = eval_js(["data/movements.js"], "MOVEMENT_TAXONOMY")
    configure_movement_taxonomy(movement_taxonomy)
    enrichments = eval_js(["data/photographer-enrichments.js"], "window.PHOTOGRAPHER_ENRICHMENTS || PHOTOGRAPHER_ENRICHMENTS || {}")
    country_overrides = eval_site_js_object("PHOTOGRAPHER_COUNTRY_OVERRIDES")
    essay_overrides = eval_js(["data/photographer-essay-overrides.js"], "window.PHOTOGRAPHER_ESSAY_OVERRIDES || {}")
    eras = eval_js([
        "data/eras.js",
        "data/content-helpers.js",
        "data/future/era-1990s.js",
        "data/future/era-2000s.js",
        "data/future/era-2010s.js",
    ], "ERAS")
    era_lookup = {era["id"]: era for era in eras}

    eras_dir = REPO / "eras"
    eras_en_dir = REPO / "en/eras"
    countries_dir = REPO / "countries"
    countries_en_dir = REPO / "en/countries"
    movements_dir = REPO / "movements"
    movements_en_dir = REPO / "en/movements"
    for d in (eras_dir, eras_en_dir, countries_dir, countries_en_dir, movements_dir, movements_en_dir):
        d.mkdir(parents=True, exist_ok=True)

    photographers_by_era = defaultdict(list)
    photographers_by_country = defaultdict(list)
    photographers_by_movement = defaultdict(list)
    for photographer in photographers:
        photographers_by_era[photographer.get("era")].append(photographer)
        country_code = photographer_country_code(photographer, enrichments, country_overrides)
        if country_code:
            ensure_country_meta(country_code)
            photographers_by_country[country_code].append(photographer)
        for movement in visible_movement_values(photographer, enrichments):
            photographers_by_movement[movement].append(photographer)

    all_nationalities = sorted([n for n in photographers_by_country.keys() if ensure_country_meta(n)], key=lambda n: country_label(n, "ja"))
    all_movements = sorted(
        [movement for movement, items in photographers_by_movement.items() if items],
        key=lambda movement: localized_movement_name(movement, movements_meta, "en").lower(),
    )

    expected_movement_files_ja = {f"{movement_slug(movement, 'ja', movements_meta)}.html" for movement in all_movements}
    expected_movement_files_en = set()
    for movement in all_movements:
        english_slug = movement_slug(movement, "en", movements_meta)
        expected_movement_files_en.add(f"{english_slug}.html")
        legacy_slug = movement_slug(movement, "ja", movements_meta)
        if legacy_slug != english_slug:
            expected_movement_files_en.add(f"{legacy_slug}.html")
    for path in movements_dir.glob("*.html"):
        if path.name not in expected_movement_files_ja:
            path.unlink()
    for path in movements_en_dir.glob("*.html"):
        if path.name not in expected_movement_files_en:
            path.unlink()

    for lang in ("ja", "en"):
        # Era pages
        for era in eras:
            era_id = era["id"]
            era_title = era.get("titleEn") if lang == "en" else era.get("title")
            short = era_short_label(era, lang)
            era_seo = ERA_SEO_OVERRIDES.get(era_id, {}).get(lang, {})
            title = era_seo.get("title") or taxonomy_page_title("era", short, lang, era_title or "")
            keyword = f"{short} | Photographers | History of Photography | Photo Coordinates |" if lang == "en" else f"{short}｜写真家｜写真史｜<a href=\"/\">写真の座標</a>｜"
            people = sort_photographers(photographers_by_era.get(era_id, []), lang)
            canonical = f"{SITE}/{'en/' if lang == 'en' else ''}eras/{era_id}.html"
            description = era_seo.get("description") or taxonomy_meta_description("era", short, lang, era_title or "")
            lead = era_lead_text(era, short, people, movements_meta, lang)
            context_html = era_context_html(era, lang)
            hero_groups = (
                f'<div class="meta-group"><div class="group-label">{"Basic facts" if lang == "en" else "基本情報"}</div><div class="mini-card-grid"><div class="mini-card"><span class="mini-card-label">{"Era" if lang == "en" else "年代"}</span><span class="mini-card-value">{esc(short)}</span></div><div class="mini-card"><span class="mini-card-label">{"Photographers" if lang == "en" else "写真家数"}</span><span class="mini-card-value">{len(people)}</span></div></div></div>'
            )
            page = render_taxonomy_page(
                lang=lang,
                page_kind="era",
                title=title,
                keywordline=keyword,
                canonical=canonical,
                description=description,
                lead=lead,
                home_href="/en/" if lang == "en" else "/",
                controls_html=(
                    render_era_select(eras, era_id, lang, "Browse eras" if lang == "en" else "年代別で見る")
                    + render_country_select(all_nationalities, None, lang, "Browse countries" if lang == "en" else "国別で見る")
                    + render_movement_select(all_movements, None, movements_meta, lang, "Browse by Movement" if lang == "en" else "表現から見る")
                    + render_related_movement_dropdown(people, movements_meta, lang).replace('class="tax-select"', 'class="tax-select filter-select nav-select"').replace('taxonomy-inline-select', '')
                ),
                hero_groups_html=hero_groups,
                context_html=context_html,
                list_title="Photographers" if lang == "en" else "写真家一覧",
                list_html=render_archive_like_list(people, lang, era_lookup, movements_meta, enrichments, country_overrides, essay_overrides),
                directory_nav_html=render_site_directory_nav(photographers, eras, all_nationalities, lang),
            )
            (eras_en_dir if lang == "en" else eras_dir).joinpath(f"{era_id}.html").write_text(page, encoding="utf-8")

        # Country pages
        for nationality in all_nationalities:
            country_meta = ensure_country_meta(nationality) or {}
            label = country_label(nationality, lang)
            short = label
            title = taxonomy_page_title("country", short, lang)
            keyword = f"{short} | Photographers | History of Photography | Photo Coordinates |" if lang == "en" else f"{short}｜写真家｜写真史｜<a href=\"/\">写真の座標</a>｜"
            people = sort_photographers(photographers_by_country.get(nationality, []), lang)
            canonical = f"{SITE}/{'en/' if lang == 'en' else ''}countries/{country_meta['slug']}.html"
            lead = country_lead_text(short, people, movements_meta, lang)
            description = taxonomy_meta_description("country", short, lang)
            hero_groups = (
                f'<div class="meta-group"><div class="group-label">{"Basic facts" if lang == "en" else "基本情報"}</div><div class="mini-card-grid"><div class="mini-card"><span class="mini-card-label">{"Country" if lang == "en" else "国"}</span><span class="mini-card-value">{esc(short)}</span></div><div class="mini-card"><span class="mini-card-label">{"Photographers" if lang == "en" else "写真家数"}</span><span class="mini-card-value">{len(people)}</span></div></div></div>'
            )
            controls_html = (
                render_country_select(all_nationalities, None, lang, "Browse countries" if lang == "en" else "国別で見る")
                + render_era_select(eras, None, lang, "Browse eras" if lang == "en" else "年代別で見る")
                + render_related_movement_dropdown(people, movements_meta, lang).replace('class="tax-select"', 'class="tax-select filter-select nav-select"').replace('taxonomy-inline-select', '')
            )
            page = render_taxonomy_page(
                lang=lang,
                page_kind="country",
                title=title,
                keywordline=keyword,
                canonical=canonical,
                description=description,
                lead=lead,
                home_href="/en/" if lang == "en" else "/",
                controls_html=controls_html,
                hero_groups_html=hero_groups,
                context_html="",
                list_title="Photographers" if lang == "en" else "写真家一覧",
                list_html=render_archive_like_list(people, lang, era_lookup, movements_meta, enrichments, country_overrides, essay_overrides),
                directory_nav_html=render_site_directory_nav(photographers, eras, all_nationalities, lang),
            )
            (countries_en_dir if lang == "en" else countries_dir).joinpath(f"{country_meta['slug']}.html").write_text(page, encoding="utf-8")

        # Movement pages
        for movement in all_movements:
            people = sort_photographers(photographers_by_movement.get(movement, []), lang)
            movement_meta = movements_meta.get(movement, {})
            movement_label = localized_movement_name(movement, movements_meta, lang)
            title = (
                movement_meta.get("titleEn" if lang == "en" else "titleJa")
                or taxonomy_page_title("movement", movement_label, lang)
            )
            keyword = f"{movement_label} | Photography Movement | History of Photography | Photo Coordinates |" if lang == "en" else f"{movement_label}｜表現｜写真史｜<a href=\"/\">写真の座標</a>｜"
            ja_href = f"{SITE}/movements/{movement_slug(movement, 'ja', movements_meta)}.html"
            en_href = f"{SITE}/en/movements/{movement_slug(movement, 'en', movements_meta)}.html"
            canonical = en_href if lang == "en" else ja_href
            movement_desc = movement_meta.get("descEn" if lang == "en" else "desc") or movement_meta.get("desc") or ""
            movement_desc = clean_context_intro(movement_desc, lang)
            lead = movement_meta.get("leadEn" if lang == "en" else "leadJa") or movement_lead_text(movement_label, movement_desc, lang)
            custom_sections = movement_meta.get("sectionsEn" if lang == "en" else "sectionsJa") or []
            sections = custom_sections or movement_auto_sections(
                movement,
                movement_label,
                movement_desc,
                people,
                eras,
                lang,
                movements_meta,
                enrichments,
                country_overrides,
                essay_overrides,
                era_lookup,
            )
            if custom_sections and movement_meta.get("appendSupportSections", lang == "en"):
                sections = sections + movement_support_sections(
                    movement,
                    people,
                    eras,
                    lang,
                    movements_meta,
                    enrichments,
                    country_overrides,
                    essay_overrides,
                    era_lookup,
                )
            lead = extend_movement_lead(lead, sections, lang)
            featured = featured_movement_photographers(people, movement, 4)
            description = (
                movement_meta.get("metaDescEn" if lang == "en" else "metaDescJa")
                or taxonomy_meta_description("movement", movement_label, lang, movement_meta=movement_meta, movement_desc=movement_desc)
            )
            sources = movement_source_links(
                movement_meta.get("sourcesEn" if lang == "en" else "sourcesJa") or movement_meta.get("sources") or [],
                featured,
                people,
                14,
            )
            context_html = render_movement_detail_html(sections, sources, lang, movements_meta)
            hero_groups = (
                f'<div class="meta-group"><div class="group-label">{"Basic facts" if lang == "en" else "基本情報"}</div><div class="mini-card-grid"><div class="mini-card"><span class="mini-card-label">{"Movement" if lang == "en" else "表現"}</span><span class="mini-card-value">{esc(movement_label)}</span></div><div class="mini-card"><span class="mini-card-label">{"Photographers" if lang == "en" else "写真家数"}</span><span class="mini-card-value">{len(people)}</span></div></div></div>'
            )
            controls_html = (
                render_era_select(eras, None, lang, "Browse eras" if lang == "en" else "年代別で見る")
                + render_country_select(all_nationalities, None, lang, "Browse countries" if lang == "en" else "国別で見る")
                + render_movement_select(all_movements, None, movements_meta, lang, "Browse by Movement" if lang == "en" else "表現から見る")
            )
            page = render_taxonomy_page(
                lang=lang,
                page_kind="movement",
                title=title,
                keywordline=keyword,
                canonical=canonical,
                description=description,
                lead=lead,
                home_href="/en/" if lang == "en" else "/",
                controls_html=controls_html,
                hero_groups_html=hero_groups,
                context_html=context_html,
                list_title="Photographers" if lang == "en" else "写真家一覧",
                list_html=render_archive_like_list(people, lang, era_lookup, movements_meta, enrichments, country_overrides, essay_overrides),
                directory_nav_html=render_site_directory_nav(photographers, eras, all_nationalities, lang),
                movements_meta=movements_meta,
                ja_href=ja_href,
                en_href=en_href,
            )
            output_slug = movement_slug(movement, lang, movements_meta)
            (movements_en_dir if lang == "en" else movements_dir).joinpath(f"{output_slug}.html").write_text(page, encoding="utf-8")
            if lang == "en":
                legacy_slug = movement_slug(movement, "ja", movements_meta)
                if legacy_slug != output_slug:
                    redirect = render_redirect_page(
                        from_url=f"{SITE}/en/movements/{legacy_slug}.html",
                        to_url=en_href,
                        label=movement_label,
                    )
                    movements_en_dir.joinpath(f"{legacy_slug}.html").write_text(redirect, encoding="utf-8")


if __name__ == "__main__":
    main()

"""The people library: one registry, portraits gathered from what the site already has, a page per person.

    python tools/build-people.py registry      # _data/people.yml: every name in entities.people, slugs, kinds, aliases
    python tools/build-people.py harvest       # the verified photographs in PORTRAITS -> assets/img/people, portraits by year, main avatar
    python tools/build-people.py portraits     # look for more: crop candidates from captioned photos in the posts into scratch/people-candidates
    python tools/build-people.py commons       # (older) the COMMONS map; PORTRAITS' commons: rows do the same now
    python tools/build-people.py pages         # _pages/people/<slug>.md for each entry, and the directory page
    python tools/build-people.py all

The registry (_data/people.yml) is the source of truth for slug, aliases, kind and
avatar; this script adds names it does not know and never overwrites what is
there. Portraits come, in order, from the scanned pages (cut by hand, see
avatar_source), from photographs inside the web interviews whose caption names
the person (face detection, the largest face), and only then from elsewhere -
Wikimedia Commons for the few public figures it has, each recorded with its
source. A person page lists and counts what the site holds on that person; the
layout (_layouts/person.html) computes the counts from the posts at build time,
so nothing here goes stale when a post is added.
"""
import argparse
import collections
import glob
import io
import re
import sys
from pathlib import Path

import yaml

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "_data" / "people.yml"
PAGES = ROOT / "_pages" / "people"
AVATARS = ROOT / "assets" / "img" / "people"

# romaji slugs for the names that get a real URL; anyone else gets pinyin
SLUGS = {
    "增田顺一": "masuda-junichi", "石原恒和": "ishihara-tsunekazu", "首藤刚志": "shudo-takeshi", "汤山邦彦": "yuyama-kunihiko",
    "杉森建": "sugimori-ken", "岩田聪": "iwata-satoru", "大森滋": "ohmori-shigeru", "田尻智": "tajiri-satoshi", "海野隆雄": "unno-takao",
    "森本茂树": "morimoto-shigeki", "久保雅一": "kubo-masakazu", "大村祐介": "ohmura-yusuke", "一之濑刚": "ichinose-go",
    "佐藤仁美": "sato-hitomi", "岩尾和昌": "iwao-kazumasa", "西野弘二": "nishino-koji", "吉田宏信": "yoshida-hironobu",
    "大谷育江": "otani-ikue", "市村正亲": "ichimura-masachika", "小笠原博之": "ogasawara-yutaka", "竹内理惠": "takeuchi-atsushi",
    "折本胜则": "orimoto-tetsuya", "小泽宗明": "ozawa-muneaki", "松村宪男": "matsumura-norio", "长畑成一郎": "nagahata-seiichiro",
    "富江慎一郎": "tomie-shinichiro", "前泽圭一": "maezawa-keiichi", "井部真那": "ibe-mana", "景山将太": "kageyama-shota",
    "野村达雄": "nomura-tatsuo", "约翰·汉克": "john-hanke", "小野寺瞬": "onodera-shun", "深谷卓": "fukaya-taku", "米谷由贵": "yonetani-yuki",
    "宗像快": "munakata-kai", "小幡敏宏": "obata-toshihiro", "渡边哲也": "watanabe-tetsuya", "太田健程": "ota-takenori",
    "西田敦子": "nishida-atsuko", "三浦昌幸": "miura-masayuki", "林原惠美": "hayashibara-megumi", "三木真一郎": "miki-shinichiro",
    "犬山犬子": "inuyama-inuko", "James Turner": "james-turner", "田谷正夫": "taya-masao", "太田哲司": "ota-tetsuji", "水口舞": "mizuguchi-mai",
    "足立美奈子": "adachi-minako", "中津井优": "nakatsui-yu", "宇都宫崇人": "utsunomiya-takato", "川岛优志": "kawashima-masashi",
    "菜花健作": "nabana-kensaku", "藤原": "fujiwara", "川内丸武史": "kawachimaru-takeshi", "田中宏和": "tanaka-hirokazu",
    "江上周作": "egami-shusaku", "中川翔子": "nakagawa-shoko", "苍井优": "aoi-yu", "桐谷美玲": "kiritani-mirei",
    "横井军平": "yokoi-gunpei", "宫本茂": "miyamoto-shigeru", "廣部圭太": "hirobe-keita", "橘庆太": "tachibana-keita", "木村KAELA": "kimura-kaela",
    "三枝成彰": "saegusa-shigeaki", "松本梨香": "matsumoto-rica", "松岛贤二": "matsushima-kenji", "小林幸子": "kobayashi-sachiko", "远藤雅伸": "endo-masanobu",
    "冈崎体育": "okazaki-taiiku", "高桥伸也": "takahashi-shinya", "武上纯希": "takegami-junki", "松本理恵": "matsumoto-rie", "北村一树": "kitamura-kazuki", "岩本翔": "iwamoto-sho",
    "村田佳奈子": "murata-kanako", "枝川拓人": "edagawa-takuto", "绫野万里奈": "ayano-marina", "阵内弘之": "jinnai-hiroyuki", "宫下尚生": "miyashita-naoki",
    "中村光一": "nakamura-koichi", "小岛秀夫": "kojima-hideo", "串田理子": "kushida-riko", "土屋润一郎": "tsuchiya-junichiro",
    "斋藤清美": "saito-kiyomi", "伏见明音": "fushimi-akane", "清水朋子": "shimizu-tomoko", "长田牧子": "osada-makiko",
    "村井由美子": "murai-yumiko", "Dimitrios Chamouratidis": "dimitrios-chamouratidis", "保谷千佳": "hoya-chika",
    "青海亮太": "aomi-ryota", "横山志织": "yokoyama-shiori", "齐藤正刚": "saito-masataka", "原田胜弘": "harada-katsuhiro",
    "相场大佑": "aiba-daisuke", "香川爱生": "kagawa-manao",
    "的场昴树": "de-chang-ang-shu", "糸井重里": "itoi-shigesato", "元宫秀介": "motomiya-shusuke", "佐佐木涉": "sasaki-wataru",
    "小宫智和": "komiya-tomokazu", "齐藤光辉": "saito-kouki", "斋藤直葵": "saito-naoki", "川村久仁美": "kawamura-kunimi",
    "姬野影丸": "himeno-kagemaru", "山下清悟": "yamashita-shingo", "大山功一": "oyama-koichi", "渡部恭己": "watanabe-yasuki",
    "中野悟史": "nakano-satoshi", "富田裕介": "tomita-yusuke", "落合阳一": "ochiai-yoichi", "长岛敦": "nagashima-atsushi",
    "近藤孝直": "kondo-takanao", "铃木庆一": "suzuki-keiichi", "齐藤优史": "saito-masafumi", "黑田英明": "kuroda-hideaki",
    "李贤贞": "hyunjung-lee", "星野正昭": "hoshino-masaaki", "川口孝司": "kawaguchi-takashi", "三津原敏": "mitsuhara-satoshi",
    "植松俊介": "uematsu-shunsuke", "伊藤博人": "ito-hiroto", "伊藤憲二郎": "ito-kenijro", "江尾可奈子": "eo-kanako",
    "つるたさや": "tsuruta-saya",
}
# JA / EN spellings, so a search for either finds the person
ALIASES = {
    "增田顺一": ["増田順一", "Junichi Masuda"], "石原恒和": ["石原恒和", "Tsunekazu Ishihara"], "首藤刚志": ["首藤剛志", "Takeshi Shudo"],
    "汤山邦彦": ["湯山邦彦", "Kunihiko Yuyama"], "杉森建": ["杉森建", "Ken Sugimori"], "岩田聪": ["岩田聡", "Satoru Iwata"],
    "大森滋": ["大森滋", "Shigeru Ohmori"], "田尻智": ["田尻智", "Satoshi Tajiri"], "海野隆雄": ["海野隆雄", "Takao Unno"],
    "森本茂树": ["森本茂樹", "Shigeki Morimoto"], "久保雅一": ["久保雅一", "Masakazu Kubo"], "大村祐介": ["大村祐介", "Yusuke Ohmura"],
    "一之濑刚": ["一之瀬剛", "Go Ichinose"], "佐藤仁美": ["佐藤仁美", "Hitomi Sato"], "岩尾和昌": ["岩尾和昌", "Kazumasa Iwao"],
    "西野弘二": ["西野弘二", "Koji Nishino"], "景山将太": ["景山将太", "Shota Kageyama"], "野村达雄": ["野村達雄", "Tatsuo Nomura"],
    "约翰·汉克": ["John Hanke"], "太田健程": ["太田健程", "Takenori Oota"], "渡边哲也": ["渡辺哲也", "Tetsuya Watanabe"],
    "西田敦子": ["西田敦子", "Atsuko Nishida"], "太田哲司": ["太田哲司"], "水口舞": ["水口舞"], "足立美奈子": ["足立美奈子", "Minako Adachi"],
    "中津井优": ["中津井優"], "前泽圭一": ["前澤圭一", "Keiichi Maezawa"], "宇都宫崇人": ["宇都宮崇人", "Takato Utsunomiya"],
    "大谷育江": ["大谷育江", "Ikue Otani"], "James Turner": ["James Turner"], "宗像快": ["宗像快", "Kai Munakata"], "小幡敏宏": ["小幡敏宏", "Toshihiro Obata"],
    "吉田宏信": ["吉田宏信", "Hironobu Yoshida"], "市村正亲": ["市村正親", "Masachika Ichimura"], "小笠原博之": ["小笠原裕", "Hiroyuki Ogasawara"], "竹内理惠": ["竹内理恵", "竹内敦", "Rie Takeuchi"],
    "折本胜则": ["折本勝則", "折本哲也", "Katsunori Orimoto"], "小泽宗明": ["小澤宗明", "小澤", "小沢宗明", "小泽达雄", "小澤達雄", "Muneaki Ozawa"], "松村宪男": ["松村憲男", "松村", "松村直树", "松村直樹", "Norio Matsumura"], "长畑成一郎": ["長畑成一郎"], "富江慎一郎": ["冨江慎一郎", "Shinichiro Tomie"],
    "宫本茂": ["宮本茂", "Shigeru Miyamoto"], "井部真那": ["井部真那", "Mana Ibe"], "小野寺瞬": ["小野寺瞬"], "深谷卓": ["深谷卓"], "米谷由贵": ["米谷由貴"],
    "林原惠美": ["林原めぐみ", "Megumi Hayashibara"], "菜花健作": ["菜花健作", "Kensaku Nabana"], "三浦昌幸": ["三浦昌幸"], "三木真一郎": ["三木眞一郎", "Shin-ichiro Miki"],
    "犬山犬子": ["犬山イヌコ", "Inuko Inuyama"], "田谷正夫": ["田谷正夫"], "凯尔·希利亚德": ["Kyle Hilliard"], "川岛优志": ["川島優志", "Masashi Kawashima"],
    "克里斯·塔普塞尔": ["Chris Tapsell"], "北村一树": ["北村一樹"], "岩本翔": ["岩本翔"], "松本梨香": ["松本梨香", "Rica Matsumoto"], "三枝成彰": ["三枝成彰", "Shigeaki Saegusa"],
    "赤木达也": ["赤木達也"], "横井军平": ["横井軍平", "Gunpei Yokoi"], "远藤雅伸": ["遠藤雅伸", "Masanobu Endo"], "小林幸子": ["小林幸子", "Sachiko Kobayashi"],
    "冈崎体育": ["岡崎体育", "Okazaki Taiiku"], "木村KAELA": ["木村カエラ", "Kaela Kimura"], "橘庆太": ["橘慶太", "Keita Tachibana"], "松本理恵": ["松本理恵", "Rie Matsumoto"],
    "武上纯希": ["武上純希", "Junki Takegami"], "本·里夫斯": ["Ben Reeves"], "韦斯利·尹-普尔": ["Wesley Yin-Poole"], "蒂姆·拉里默": ["Tim Larimer"],
    "松岛贤二": ["松島賢二", "Kenji Matsushima"], "高桥伸也": ["高橋伸也", "Shinya Takahashi"], "廣部圭太": ["廣部圭太", "Keita Hirobe"], "野村达雄": ["野村達雄", "Tatsuo Nomura"],
    "村田佳奈子": ["村田佳奈子", "Kanako Murata"], "枝川拓人": ["枝川拓人", "Takuto Edagawa"], "绫野万里奈": ["綾野万里奈", "Marina Ayano"],
    "阵内弘之": ["陣内弘之", "Hiroyuki Jinnai"], "宫下尚生": ["宮下尚生", "Naoki Miyashita"],
    "川内丸武史": ["河内丸武史", "Takeshi Kawachimaru"],
    "中村光一": ["中村光一", "Koichi Nakamura"], "小岛秀夫": ["小島秀夫", "Hideo Kojima"], "串田理子": ["串田理子", "Riko Kushida"],
    "土屋润一郎": ["土屋潤一郎", "Junichiro Tsuchiya"], "斋藤清美": ["斎藤清美", "Kiyomi Saito"], "伏见明音": ["伏見あかね", "Akane Fushimi"],
    "清水朋子": ["清水朋子", "Tomoko Shimizu"], "长田牧子": ["長田牧子", "Makiko Osada"], "村井由美子": ["村井由美子", "Yumiko Murai"],
    "Dimitrios Chamouratidis": ["Dimitrios Chamouratidis"], "保谷千佳": ["保谷千佳", "Chika Hoya"], "青海亮太": ["青海亮太", "Ryota Aomi"],
    "横山志织": ["横山志織", "Shiori Yokoyama"], "齐藤正刚": ["斉藤正剛", "Masataka Saito"], "原田胜弘": ["原田勝弘", "Katsuhiro Harada"],
    "相场大佑": ["相場大佑", "Daisuke Aiba"], "香川爱生": ["香川愛生", "Manao Kagawa"],
    "的场昴树": ["的場昴樹", "的场昂树", "Koki Matoba"], "糸井重里": ["糸井重里", "Shigesato Itoi"],
    "元宫秀介": ["元宮秀介", "Shusuke Motomiya"], "佐佐木涉": ["佐々木渉", "Wataru Sasaki"],
    "小宫智和": ["こみやトモカズ", "Tomokazu Komiya"], "齐藤光辉": ["斉藤コーキ", "齐藤Kouki", "Kouki Saitou"],
    "斋藤直葵": ["さいとうなおき", "Naoki Saito"], "川村久仁美": ["川村久仁美", "Kunimi Kawamura"],
    "姬野影丸": ["姫野かげまる", "Kagemaru Himeno"], "山下清悟": ["山下清悟", "Shingo Yamashita"],
    "大山功一": ["大山功一", "Kouichi Ooyama"], "渡部恭己": ["渡部恭己", "Yasuki Watanabe"],
    "中野悟史": ["中野悟史", "Satoshi Nakano"], "富田裕介": ["富田裕介", "Yusuke Tomita"],
    "落合阳一": ["落合陽一", "Yoichi Ochiai"], "长岛敦": ["長島敦", "Atsushi Nagashima"],
    "近藤孝直": ["近藤孝直", "Takanao Kondo"], "铃木庆一": ["鈴木慶一", "Keiichi Suzuki"],
}
# not people: the anime's cast, who the memoir chapters tag as if they were
CHARACTERS = {"超梦", "小智", "小次郎", "武藏", "梦幻", "小刚", "喵喵", "皮卡丘", "小霞", "大木博士", "N", "火箭队", "萨卡基", "乔伊", "小爱", "小建", "盖奇斯", "AZ", "布拉塔诺博士", "弗拉达利", "莎娜", "坂木", "古兹马", "花子", "正辉", "洛奇亚", "吉尔露太", "芙芦拉", "急冻鸟", "闪电鸟", "火焰鸟", "炎帝", "小美", "御前样"}
# real people who are only quoted or cited in the memoir - no page, not in the directory
FIGURES = {"芥川龙之介", "司马辽太郎", "盐野七生", "萨蒂亚吉特·雷伊", "玛丽·雪莱", "阿尔伯特·爱因斯坦", "爱因斯坦", "弗朗西斯·福特·科波拉", "黑泽明", "笛卡尔", "赤冢不二夫", "吉拉尔丹", "宫崎骏", "押井守", "手冢治虫", "牛顿", "居里夫人", "宇野重吉", "斋藤武市", "桥本忍", "川村元気", "椙山浩一", "大宅壮一", "富野由悠季", "广末凉子", "松隆子", "罗伯特·奥特曼", "汤浅政明", "小黑祐一郎"}


def posts():
    out = []
    for p in sorted(glob.glob(str(ROOT / "_posts" / "*.md"))):
        t = io.open(p, encoding="utf-8").read()
        m = re.match(r"^---\r?\n(.*?)\r?\n---", t, re.S)
        if not m:
            continue
        try:
            fm = yaml.safe_load(m.group(1)) or {}
        except yaml.YAMLError:
            continue
        if fm.get("layout") not in ("interview-editorial", "parallel-translation"):
            continue
        fm["_path"] = p
        out.append(fm)
    return out


def load_registry():
    if REGISTRY.exists():
        return yaml.safe_load(io.open(REGISTRY, encoding="utf-8")) or []
    return []


def save_registry(entries):
    header = "\n".join([
        "# 人物库：站内 entities.people 的每个名字一条。slug 定 URL（/people/<slug>/），avatar 是主头像，",
        "# portraits 是不同时期的照片（image / year / source），avatar_source 记主头像出处；aliases 供检索；",
        "# kind=character 是动画角色、kind=figure 是只被引述的人物，都不建人物页。由 tools/build-people.py 维护：registry 只添加不覆盖，",
        "# harvest 按脚本里 PORTRAITS 表（已核对过身份的照片）裁头像；portraits 里的 post 是照片所在的条目，该条目优先显示这张。",
        "# kind=staff 是只出现在游戏 staff 名单里的人（tools/build-credits-site.py 按门槛追加，credits_key 对 archive/credits/index.yml），建页但不进受访者目录。",
        "",
    ])
    io.open(REGISTRY, "w", encoding="utf-8", newline="\n").write(header + yaml.safe_dump(entries, allow_unicode=True, sort_keys=False, width=1000))


def needs_quote(v):
    return bool(re.search(r"[:#\[\]{}&*!|>'\"%@`,]|^\s|\s$", str(v)))


def json_str(v):
    import json
    return json.dumps(str(v), ensure_ascii=False)


def slug_for(name):
    if name in SLUGS:
        return SLUGS[name]
    if re.match(r"^[A-Za-z .'-]+$", name):
        return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    if re.match(r"^[A-Z]\.[A-Z]\.$", name):          # GF's initials-only staff
        return "gf-" + name.replace(".", "").lower()
    from pypinyin import lazy_pinyin
    s = "-".join(lazy_pinyin(re.sub(r"[·・]", "", name)))
    s = re.sub(r"[^a-z0-9-]+", "", s.lower())     # a kana or a symbol that pinyin passed through
    return re.sub(r"-{2,}", "-", s).strip("-")


def cmd_registry():
    entries = load_registry()
    known = {e["name"]: e for e in entries}
    counts = collections.Counter()
    for fm in posts():
        for n in (fm.get("entities") or {}).get("people") or []:
            counts[n] += 1
    added = 0
    for name, _ in counts.most_common():
        if name in known:
            e = known[name]
            e.setdefault("slug", slug_for(name))
            if name in ALIASES and not e.get("aliases"):
                e["aliases"] = ALIASES[name]
            continue
        e = {"name": name, "slug": slug_for(name)}
        if name in CHARACTERS:
            e["kind"] = "character"
        elif name in FIGURES:
            e["kind"] = "figure"
        if name in ALIASES:
            e["aliases"] = ALIASES[name]
        entries.append(e)
        known[name] = e
        added += 1
    # the same slug for two names would be two pages at one URL
    seen = {}
    for e in entries:
        s = e["slug"]
        if s in seen and seen[s] != e["name"]:
            e["slug"] = s + "-" + str(sum(1 for x in entries if x["slug"].startswith(s)))
        seen[e["slug"]] = e["name"]
    save_registry(entries)
    print(f"registry: {len(entries)} names ({added} added), {sum(1 for e in entries if e.get('avatar'))} with a portrait")


# ---------------------------------------------------------------- portraits
def cmd_portraits():
    import cv2
    import numpy as np
    casc = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
    entries = load_registry()
    known = {e["name"]: e for e in entries}
    # every picture inside a post whose caption opens with a person's name
    cands = collections.defaultdict(list)
    for fm in posts():
        people = (fm.get("entities") or {}).get("people") or []
        for it in fm.get("parallel_items") or []:
            if not (isinstance(it, dict) and it.get("type") == "image" and it.get("image")):
                continue
            cap = (it.get("caption") or it.get("alt") or "").strip()
            for n in people:
                if n in CHARACTERS or known.get(n, {}).get("avatar"):
                    continue
                spaced = n[:2] + " " + n[2:] if len(n) >= 3 and re.match(r"^[一-鿿]+$", n) else n
                head = cap[:14]
                if n in head or spaced in head or (n.replace("·", " ") in head):
                    cands[n].append((it["image"], cap, Path(fm["_path"]).name))
    done = 0
    for name, items in cands.items():
        best = None
        for img_path, cap, post in items:
            f = ROOT / img_path.lstrip("/")
            if not f.exists():
                continue
            img = cv2.imdecode(np.frombuffer(f.read_bytes(), np.uint8), cv2.IMREAD_COLOR)
            if img is None:
                continue
            g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            faces = casc.detectMultiScale(g, 1.08, 6, minSize=(48, 48))
            if len(faces) == 0:
                continue
            # a portrait caption names one person; take the largest face, prefer pictures with a single one
            x, y, w, h = max((tuple(int(v) for v in b) for b in faces), key=lambda b: b[2] * b[3])
            score = w * h * (1.5 if len(faces) == 1 else 1.0)
            if best is None or score > best[0]:
                best = (score, img, (x, y, w, h), img_path, cap, post)
        if not best:
            continue
        _, img, (x, y, w, h), img_path, cap, post = best
        H, W = img.shape[:2]
        side = int(max(w, h) * 1.7)
        cx, cy = x + w // 2, y + h // 2
        x0 = max(0, cx - side // 2); y0 = max(0, cy - side // 2)
        x1 = min(W, x0 + side); y1 = min(H, y0 + side); x0 = max(0, x1 - side); y0 = max(0, y1 - side)
        crop = cv2.resize(img[y0:y1, x0:x1], (240, 240), interpolation=cv2.INTER_AREA)
        e = known[name]
        e.setdefault("slug", slug_for(name))
        # a candidate, not a portrait: the captions in some imported posts (社長が訊く) are shifted
        # against the photographs, so each crop is looked at before it goes into the registry
        cand_dir = ROOT / "scratch" / "people-candidates"
        cand_dir.mkdir(parents=True, exist_ok=True)
        ok, buf = cv2.imencode(".jpg", crop, [cv2.IMWRITE_JPEG_QUALITY, 86])
        (cand_dir / (e["slug"] + ".jpg")).write_bytes(buf.tobytes())
        (cand_dir / (e["slug"] + ".txt")).write_text(chr(10).join([name, f"{post} · {cap}", img_path]) + chr(10), encoding="utf-8")
        done += 1
        print(f"  {name:8s} <- {img_path.split('/')[-2][:40]}/{img_path.split('/')[-1]}  ({cap[:30]})")
    print(f"portraits: {done} candidates in scratch/people-candidates - check each against its caption, then copy the good ones to assets/img/people and fill avatar / avatar_source in the registry")


# ---------------------------------------------------------------- commons
# The few people the site has no photograph of and Wikimedia Commons does, under a
# licence that allows reuse with attribution; the attribution goes into avatar_source.
COMMONS = {
    "约翰·汉克": "File:John Hanke by Gage Skidmore.jpg",
    "首藤刚志": "File:Takeshinoshasin.JPG",
    "中川翔子": "File:Rogue One- A Star Wars Story Japan Premiere Red Carpet- Nakagawa Shoko (35629525582).jpg",  # Wikidata Q685028 的 P18 之一
}


def cmd_commons():
    import json
    import urllib.parse
    import urllib.request
    import cv2
    import numpy as np
    casc = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
    entries = load_registry()
    known = {e["name"]: e for e in entries}
    hdr = {"User-Agent": "pokeamice-docs/1.0 (docs.pokeamice.com)"}
    for name, title in COMMONS.items():
        e = known.get(name)
        if not e or e.get("avatar"):
            continue
        u = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode({"format": "json", "action": "query", "titles": title, "prop": "imageinfo", "iiprop": "url|extmetadata", "iiurlwidth": "800"})
        d = json.load(urllib.request.urlopen(urllib.request.Request(u, headers=hdr), timeout=60))
        ii = next(iter(d["query"]["pages"].values()))["imageinfo"][0]
        em = ii.get("extmetadata", {})
        licence = em.get("LicenseShortName", {}).get("value", "")
        artist = re.sub(r"<[^>]+>", "", em.get("Artist", {}).get("value", "")).strip()
        raw = urllib.request.urlopen(urllib.request.Request(ii.get("thumburl") or ii["url"], headers=hdr), timeout=120).read()
        img = cv2.imdecode(np.frombuffer(raw, np.uint8), cv2.IMREAD_COLOR)
        g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        faces = casc.detectMultiScale(g, 1.08, 6, minSize=(48, 48))
        H, W = img.shape[:2]
        if len(faces):
            x, y, w, h = max((tuple(int(v) for v in b) for b in faces), key=lambda b: b[2] * b[3])
            side = int(max(w, h) * 1.7); cx, cy = x + w // 2, y + h // 2
        else:
            side = min(W, H); cx, cy = W // 2, H // 2
        x0 = max(0, cx - side // 2); y0 = max(0, cy - side // 2)
        x1 = min(W, x0 + side); y1 = min(H, y0 + side); x0 = max(0, x1 - side); y0 = max(0, y1 - side)
        crop = cv2.resize(img[y0:y1, x0:x1], (240, 240), interpolation=cv2.INTER_AREA)
        e.setdefault("slug", slug_for(name))
        AVATARS.mkdir(parents=True, exist_ok=True)
        ok, buf = cv2.imencode(".jpg", crop, [cv2.IMWRITE_JPEG_QUALITY, 86])
        (AVATARS / (e["slug"] + ".jpg")).write_bytes(buf.tobytes())
        e["avatar"] = f"/assets/img/people/{e['slug']}.jpg"
        e["avatar_source"] = f"Wikimedia Commons {title} · {artist} · {licence}"
        print(f"  {name}: {title} ({licence}, {artist})")
    save_registry(entries)


# ---------------------------------------------------------------- harvest
# Photographs whose subject is settled - by the name printed next to it (the 1996 図鑑,
# the staff blog's signed posts), by the original page's markup (社長が訊く: each photo
# follows the box of the person it shows; the importer's captions got the 岩田 ones wrong),
# or by the wiki page it illustrates. src is a path under the repo, a URL, "commons:File:…"
# (licence and author are looked up and recorded) or "bulba:File:…" (the Bulbagarden
# archive). post is the stem of the _posts file the photo comes from, so that entry shows
# this picture rather than the main one; main=True makes it the main portrait. box is an
# explicit face box (x, y, w, h) for a page with several faces on it.
_GF = "assets/images/gamefreak-legacy/staff/"
_IA = "assets/img/interviews/"
_ZUKAN = "https://gallery.pokeamice.com/scan-archive/shodai-zukan-1996-staff-interview/pages/"
_FAMI_POKOPIA = "https://cimg.kgl-systems.io/camion/files/66124/thumbnail_yALX.png?x=1280"   # the article's four-up thumbnail, the profile avatars are its faces
PORTRAITS = [
    # Game Freak staff blog 「晴れたり時々曇ったり」- the writer's own photo in a signed post
    dict(name="海野隆雄", year=2009, src=_GF + "155/unno091120-83ab7cdd.jpg", source="Game Freak 员工博客 2009-11-20「ＨＧ・ＳＳ 語っちゃいます！ その6」", post="2009-11-20-gamefreak-staff-155"),
    dict(name="大村祐介", year=2010, src=_GF + "207/bw101112-bde32c5b.jpg", box=(140, 25, 60, 70), source="Game Freak 员工博客 2010-11-12「ブラック・ホワイトのつくりかた 第7回」", post="2010-11-12-gamefreak-staff-207"),
    dict(name="吉田宏信", year=2008, src=_GF + "89/yoshida080926-7777eb49.jpg", box=(40, 15, 70, 80), source="Game Freak 员工博客 2008-09-26「プラチナここだけの話 第1回」", post="2008-09-26-gamefreak-staff-89"),
    dict(name="吉田宏信", year=2013, src=_IA + "2013-09-21-interview-nintendolife-2013-xy/005.webp", source="Nintendo Life 2013-09-21《宝可梦 X／Y》访谈 · 题图注 Hironobu Yoshida", post="2013-09-21-interview-nintendolife-2013-xy"),
    dict(name="松岛贤二", year=2009, src=_GF + "160/matsushima091218-f0bf25c7.jpg", source="Game Freak 员工博客 2009-12-18「ＨＧ・ＳＳ 語っちゃいます！ 最終回」", post="2009-12-18-gamefreak-staff-160"),
    dict(name="松岛贤二", year=2010, src=_GF + "206/bw101105-77d7c4a5.jpg", box=(120, 25, 65, 75), source="Game Freak 员工博客 2010-11-05「ブラック・ホワイトのつくりかた 第6回」", post="2010-11-05-gamefreak-staff-206"),
    dict(name="James Turner", year=2010, src=_GF + "204/bw101022-93dde018.jpg", source="Game Freak 员工博客 2010-10-22「ブラック・ホワイト 開発者インタビュー 第4弾」", post="2010-10-22-gamefreak-staff-204"),
    dict(name="森本茂树", year=2009, src=_GF + "142/morimoto090911-3aedbd5f.jpg", source="Game Freak 员工博客 2009-09-11", post="2009-09-11-gamefreak-staff-142"),
    dict(name="森本茂树", year=2010, src=_GF + "182/morimoto100514_1-2fbbd466.jpg", source="Game Freak 员工博客 2010-05-14", post="2010-05-14-gamefreak-staff-182"),
    dict(name="一之濑刚", year=2009, src=_GF + "151/ichinose091027-025b3780.jpg", source="Game Freak 员工博客 2009-10-27「ＨＧ・ＳＳ 語っちゃいます！ その3」", post="2009-10-27-gamefreak-staff-151"),
    dict(name="景山将太", year=2009, src=_GF + "153/kageyama091106-6457cc0e.jpg", source="Game Freak 员工博客 2009-11-06「ＨＧ・ＳＳ 語っちゃいます！ その4」", post="2009-11-06-gamefreak-staff-153"),
    dict(name="大森滋", year=2009, src=_GF + "148/ohmori091009-767adcf0.jpg", source="Game Freak 员工博客 2009-10-09「ＨＧ・ＳＳ 語っちゃいます！ その1」", post="2009-10-09-gamefreak-staff-148"),
    dict(name="太田哲司", year=2008, src=_GF + "90/tetsuzi081003-ecfe4970.jpg", box=(55, 35, 75, 85), source="Game Freak 员工博客 2008-10-03「プラチナここだけの話 第2回」", post="2008-10-03-gamefreak-staff-90"),
    # 社長が訊く - the photo follows the speaker's box on nintendo.co.jp (checked against the page)
    dict(name="小笠原博之", year=2011, main=True, src=_IA + "2011-06-16-interview-iwata-asks-pokedex-3d-bw-chapter-1/photo2.jpg", source="社長が訊く『ポケモン立体図鑑BW』第1章 photo2", post="2011-06-16-interview-iwata-asks-pokedex-3d-bw-chapter-1-three-minute-download"),
    dict(name="竹内理惠", year=2011, main=True, src=_IA + "2011-06-16-interview-iwata-asks-pokedex-3d-bw-chapter-1/photo3.jpg", source="社長が訊く『ポケモン立体図鑑BW』第1章 photo3", post="2011-06-16-interview-iwata-asks-pokedex-3d-bw-chapter-1-three-minute-download"),
    dict(name="折本胜则", year=2011, main=True, src=_IA + "2011-06-16-interview-iwata-asks-pokedex-3d-bw-chapter-1/photo4.jpg", source="社長が訊く『ポケモン立体図鑑BW』第1章 photo4", post="2011-06-16-interview-iwata-asks-pokedex-3d-bw-chapter-1-three-minute-download"),
    dict(name="石原恒和", year=2011, src=_IA + "2011-06-16-interview-iwata-asks-pokedex-3d-bw-chapter-1/photo1.jpg", source="社長が訊く『ポケモン立体図鑑BW』第1章 photo1", post="2011-06-16-interview-iwata-asks-pokedex-3d-bw-chapter-1-three-minute-download"),
    dict(name="松村宪男", year=2011, main=True, src=_IA + "2011-08-04-interview-iwata-asks-super-pokemon-rumble-chapter-1/photo2.jpg", source="社長が訊く『スーパーポケモンスクランブル』第1章 photo2", post="2011-08-04-interview-iwata-asks-super-pokemon-rumble-chapter-1-even-my-wife"),
    dict(name="小泽宗明", year=2011, main=True, src=_IA + "2011-08-04-interview-iwata-asks-super-pokemon-rumble-chapter-1/photo3.jpg", source="社長が訊く『スーパーポケモンスクランブル』第1章 photo3", post="2011-08-04-interview-iwata-asks-super-pokemon-rumble-chapter-1-even-my-wife"),
    dict(name="长畑成一郎", year=2012, main=True, src=_IA + "2012-11-22-interview-iwata-asks-gates-to-infinity-chapter-1/photo1.jpg", source="社長が訊く『ポケモン不思議のダンジョン マグナゲートと∞迷宮』第1章 photo1", post="2012-11-22-interview-iwata-asks-gates-to-infinity-chapter-1-impossible-combination"),
    dict(name="富江慎一郎", year=2012, main=True, src=_IA + "2012-11-22-interview-iwata-asks-gates-to-infinity-chapter-1/photo2.jpg", source="社長が訊く『ポケモン不思議のダンジョン マグナゲートと∞迷宮』第1章 photo2", post="2012-11-22-interview-iwata-asks-gates-to-infinity-chapter-1-impossible-combination"),
    dict(name="石原恒和", year=2012, src=_IA + "2012-11-22-interview-iwata-asks-gates-to-infinity-chapter-1/photo3.jpg", source="社長が訊く『ポケモン不思議のダンジョン マグナゲートと∞迷宮』第1章 photo3", post="2012-11-22-interview-iwata-asks-gates-to-infinity-chapter-1-impossible-combination"),
    dict(name="岩田聪", year=2012, src=_IA + "2012-11-22-interview-iwata-asks-gates-to-infinity-chapter-1/photo4.jpg", source="社長が訊く『ポケモン不思議のダンジョン マグナゲートと∞迷宮』第1章 photo4", post="2012-11-22-interview-iwata-asks-gates-to-infinity-chapter-1-impossible-combination"),
    # ポケットモンスター図鑑 (1996) staff pages - the name is printed beside each photo
    dict(name="渡边哲也", year=1996, src=_ZUKAN + "p143_p141_ch6_interview_part7.jpg", box=(229, 161, 116, 116), source="ポケットモンスター図鑑 1996 P.141", post="1996-04-05-scan-shodai-zukan-1996-staff-interview"),
    dict(name="藤原基史", year=1996, main=True, src=_ZUKAN + "p143_p141_ch6_interview_part7.jpg", box=(858, 154, 116, 116), source="ポケットモンスター図鑑 1996 P.141（藤原基史）", post="1996-04-05-scan-shodai-zukan-1996-staff-interview"),
    dict(name="西田敦子", year=1996, src=_ZUKAN + "p144_p142_ch6_interview_part8.jpg", box=(901, 137, 106, 106), source="ポケットモンスター図鑑 1996 P.142", post="1996-04-05-scan-shodai-zukan-1996-staff-interview"),
    dict(name="西野弘二", year=1996, src=_ZUKAN + "p144_p142_ch6_interview_part8.jpg", box=(205, 109, 127, 127), source="ポケットモンスター図鑑 1996 P.142", post="1996-04-05-scan-shodai-zukan-1996-staff-interview"),
    # inside other posts
    dict(name="久保雅一", year=2021, main=True, box=(500, 190, 320, 350), src=_IA + "2021-10-25-interview-hobonichi-2021-kubo/001.webp", source="ほぼ日刊イトイ新聞「編集とは何か。12 小学館 久保雅一さん」（2021）", post="2021-10-25-interview-hobonichi-2021-kubo"),
    dict(name="增田顺一", year=2014, src=_IA + "2014-10-31-interview-2083-gamefreak-sound-team-red-green-to-oras/img01.jpg", source="2083WEB 2014-10 GAME FREAK サウンドチーム インタビュー", post="2014-10-31-interview-2083-gamefreak-sound-team-red-green-to-oras"),
    dict(name="佐藤仁美", year=2014, src=_IA + "2014-10-31-interview-2083-gamefreak-sound-team-red-green-to-oras/img02.jpg", box=(100, 40, 70, 80), source="2083WEB 2014-10 GAME FREAK サウンドチーム インタビュー（左）", post="2014-10-31-interview-2083-gamefreak-sound-team-red-green-to-oras"),
    # 足立美奈子 2014（2083WEB img02 右）撤掉：她侧身背对镜头，裁出来是后脑勺（2026-10-01 比脸查出）
    dict(name="廣部圭太", year=2014, main=True, src=_IA + "2014-05-01-tpc-global-hirobe/profimg.webp", source="株式会社ポケモン 採用サイト インタビュー（2014）", post="2014-05-01-interview-tpc-global-business-hirobe"),
    dict(name="岩尾和昌", year=2022, main=True, src="https://gallery.pokeamice.com/008gUrWjgy1h6zitw3w8pj307s07s75b.jpg", source="日本ゲーム大賞2022 優秀賞 受賞コメントページ", post="2022-10-10-[采访]-宝可梦传说阿尔宙斯-日本游戏大赏-岩尾获奖感言"),
    # CEDiL - every CEDEC talk's page carries its speakers' photographs (cedil_sessions/speaker/<id>/photo)
    dict(name="前泽圭一", year=2026, main=True, src="https://cedil.cesa.or.jp/cedil_sessions/speaker/6586/photo", source="CEDiL 講演者プロフィール（CEDEC 2026 セッション 3366）", post="2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck"),
    dict(name="前泽圭一", year=2023, src="https://cedil.cesa.or.jp/cedil_sessions/speaker/5512/photo", source="CEDiL 講演者プロフィール（CEDEC 2023 セッション 2782）", post="2023-08-25-interview-cedec-2023-paldea-rendering-pipeline-maeza"),
    dict(name="前泽圭一", year=2022, src="https://cedil.cesa.or.jp/cedil_sessions/speaker/5155/photo", source="CEDiL 講演者プロフィール（CEDEC 2022 セッション 2586）", post="2022-08-25-interview-cedec-2022-legends-arceus-scarlet-violet-pipeline"),
    dict(name="Alfredo Spadafina", year=2026, main=True, src="https://cedil.cesa.or.jp/cedil_sessions/speaker/6587/photo", source="CEDiL 講演者プロフィール（CEDEC 2026 セッション 3366）", post="2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck"),
    dict(name="赤木达也", year=2026, main=True, src="https://cedil.cesa.or.jp/cedil_sessions/speaker/6588/photo", source="CEDiL 講演者プロフィール（CEDEC 2026 セッション 3366）", post="2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck"),
    dict(name="宗像快", year=2026, main=True, src="https://cedil.cesa.or.jp/cedil_sessions/speaker/6638/photo", source="CEDiL 講演者プロフィール（CEDEC 2026 セッション 3390）", post="2026-07-22-interview-cedec-2026-battle-system-deck"),
    dict(name="小幡敏宏", year=2026, main=True, src="https://cedil.cesa.or.jp/cedil_sessions/speaker/6639/photo", source="CEDiL 講演者プロフィール（CEDEC 2026 セッション 3390）", post="2026-07-22-interview-cedec-2026-battle-system-deck"),
    # 2026 那张是 96×128 的全身小照：给脸框（YuNet 找的），主头像用 2023 那张清楚的（2026-10-01）
    dict(name="髙山玲央名", year=2026, box=(27, 16, 28, 32), src="https://cedil.cesa.or.jp/cedil_sessions/speaker/6539/photo", source="CEDiL 講演者プロフィール（CEDEC 2026 セッション 3341）", post="2026-07-22-interview-cedec-2026-za-kubernetes-windows-containers"),
    dict(name="髙山玲央名", year=2023, main=True, src="https://cedil.cesa.or.jp/cedil_sessions/speaker/5535/photo", source="CEDiL 講演者プロフィール（CEDEC 2023 セッション 2792）"),
    dict(name="一之濑刚", year=2023, src="https://cedil.cesa.or.jp/cedil_sessions/speaker/5584/photo", source="CEDiL 講演者プロフィール（CEDEC 2023 セッション 2819）", post="2023-08-25-interview-cedec-2023-sound-design-ichinose-paldea"),
    dict(name="北村一树", year=2023, main=True, src="https://cedil.cesa.or.jp/cedil_sessions/speaker/5585/photo", source="CEDiL 講演者プロフィール（CEDEC 2023 セッション 2819）", post="2023-08-25-interview-cedec-2023-sound-design-ichinose-paldea"),
    dict(name="岩本翔", year=2023, main=True, src="https://cedil.cesa.or.jp/cedil_sessions/speaker/5586/photo", source="CEDiL 講演者プロフィール（CEDEC 2023 セッション 2819）", post="2023-08-25-interview-cedec-2023-sound-design-ichinose-paldea"),
    # the interviewee profiles the web articles open with - a photograph per speaker; a group shot is cut by face box
    dict(name="村田佳奈子", year=2026, main=True, src=_FAMI_POKOPIA, box=(153, 266, 106, 106), source="ファミ通.com 2026-02-16『ぽこ あ ポケモン』開発インタビュー（サムネイル左から1人目）", post="2026-02-16-interview-famitsu-2026-pokopia"),
    dict(name="大森滋", year=2026, src=_FAMI_POKOPIA, box=(446, 103, 111, 111), source="ファミ通.com 2026-02-16『ぽこ あ ポケモン』開発インタビュー（サムネイル左から2人目）", post="2026-02-16-interview-famitsu-2026-pokopia"),
    dict(name="大森滋", year=2026, src=_IA + "2026-10-12-interview-denfami-2026-ame-nochi-hareonna-ohmori/001.webp", box=(660, 100, 470, 500), source="電ファミニコゲーマー 2026-10-12『雨のちハレ女』大森滋インタビュー（撮影：永山亘）", post="2026-10-12-interview-denfami-2026-ame-nochi-hareonna-ohmori"),
    dict(name="枝川拓人", year=2026, main=True, src=_FAMI_POKOPIA, box=(736, 157, 113, 113), source="ファミ通.com 2026-02-16『ぽこ あ ポケモン』開発インタビュー（サムネイル左から3人目）", post="2026-02-16-interview-famitsu-2026-pokopia"),
    dict(name="绫野万里奈", year=2026, main=True, src=_FAMI_POKOPIA, box=(925, 268, 108, 108), source="ファミ通.com 2026-02-16『ぽこ あ ポケモン』開発インタビュー（サムネイル左から4人目）", post="2026-02-16-interview-famitsu-2026-pokopia"),
    dict(name="阵内弘之", year=2018, main=True, src="https://www.famitsu.com/images/000/154/405/y_5ab938900d505.jpg", source="ファミ通.com 2018-03-30『名探偵ピカチュウ』開発陣インタビュー（プロフィール写真）", post="2018-03-30-interview-famitsu-detective-pikachu-jinnai-miyashita"),
    dict(name="宫下尚生", year=2018, main=True, src="https://www.famitsu.com/images/000/154/405/y_5ab938f100a5d.jpg", box=(200, 70, 130, 140), source="ファミ通.com 2018-03-30『名探偵ピカチュウ』開発陣インタビュー（プロフィール写真）", post="2018-03-30-interview-famitsu-detective-pikachu-jinnai-miyashita"),
    dict(name="米谷由贵", year=2023, main=True, src=_IA + "2023-04-19-interview-cgworld-2023-sv-making-1/004.webp", box=(260, 71, 169, 169), source="CGWORLD 2023-04『ポケットモンスター スカーレット・バイオレット』メイキング PART3（左から米谷由貴、小野寺瞬、深谷卓）", post="2023-04-19-interview-cgworld-2023-sv-making-1"),
    dict(name="小野寺瞬", year=2023, main=True, src=_IA + "2023-04-19-interview-cgworld-2023-sv-making-1/004.webp", box=(856, 60, 161, 161), source="CGWORLD 2023-04『ポケットモンスター スカーレット・バイオレット』メイキング PART3（左から米谷由貴、小野寺瞬、深谷卓）", post="2023-04-19-interview-cgworld-2023-sv-making-1"),
    dict(name="深谷卓", year=2023, main=True, src=_IA + "2023-04-19-interview-cgworld-2023-sv-making-1/004.webp", box=(1564, 94, 164, 164), source="CGWORLD 2023-04『ポケットモンスター スカーレット・バイオレット』メイキング PART3（左から米谷由貴、小野寺瞬、深谷卓）", post="2023-04-19-interview-cgworld-2023-sv-making-1"),
    dict(name="中津井优", main=True, src="https://media.pocketmonsters.net/staff/10488/main.png", source="PocketMonsters.Net スタッフページ 10488（雑誌掲載のプランナー紹介写真）"),
    # GAME FREAK 採用 Crosstalk デザイナー対談 (2021): the page signs her H.T.; the CG director of Legends: Arceus, the director of Legends: Z-A
    dict(name="栃木遥", year=2021, main=True, src=_IA + "2021-gamefreak-crosstalk-designer/member-ht.jpg", box=(100, 20, 350, 350), source="GAME FREAK 採用 Crosstalk「デザイナー対談」2021 member-ht", post="2021-12-27-interview-gamefreak-crosstalk-designer"),
    dict(name="武上纯希", main=True, src="https://lain.bgm.tv/pic/crt/l/f7/77/294_prsn_oZe70.jpg", source="Bangumi 番组计划 person/294"),
    dict(name="远藤雅伸", main=True, src="https://unavatar.io/x/evezoo", source="X @evezoo プロフィール写真（2026-09 取得）"),
    # Fami通.com 2013-08-14 『ソリティ馬』の開発者に聞く！: a single portrait of each of the three, every one named by the page's own caption (▲…氏)
    dict(name="一之濑刚", year=2013, src=_IA + "2013-08-14-interview-famitsu-2013-solitiba/006.webp", source="ファミ通.com 2013-08-14『ソリティ馬』の開発者に聞く！（▲一之瀬剛氏）", post="2013-08-14-interview-famitsu-2013-solitiba"),
    dict(name="小幡敏宏", year=2013, src=_IA + "2013-08-14-interview-famitsu-2013-solitiba/009.webp", source="ファミ通.com 2013-08-14『ソリティ馬』の開発者に聞く！（▲小幡敏宏氏）", post="2013-08-14-interview-famitsu-2013-solitiba"),
    dict(name="田谷正夫", year=2013, main=True, src=_IA + "2013-08-14-interview-famitsu-2013-solitiba/003.webp", source="ファミ通.com 2013-08-14『ソリティ馬』の開発者に聞く！（▲田谷正夫氏）", post="2013-08-14-interview-famitsu-2013-solitiba"),
    # 読売新聞オンライン 2025-07-22: the one photograph of the interviewee, with plush Pokemon (the page gives no caption; he is the only person interviewed)
    dict(name="增田顺一", year=2025, src=_IA + "2025-07-22-interview-yomiuri-2025-pokepark-kanto-masuda/002.webp", box=(290, 40, 300, 300), source="読売新聞オンライン 2025-07-22 増田順一・チーフ・クリエイティブ・フェロー（写真）", post="2025-07-22-interview-yomiuri-2025-pokepark-kanto-masuda"),
    # the wikis - Bulbapedia's staff pages and the Nintendo Wiki on Fandom, when the site has nothing better
    dict(name="海野隆雄", main=True, src="bulba:File:Takao_Unno.png", source="Bulbapedia File:Takao_Unno.png"),
    dict(name="海野隆雄", src="https://static.wikia.nocookie.net/nintendo/images/2/24/Takao_Unno-0.jpg/revision/latest?path-prefix=en", source="Nintendo Wiki (Fandom) File:Takao_Unno-0.jpg"),
    dict(name="汤山邦彦", main=True, src="https://static.wikia.nocookie.net/nintendo/images/c/c1/Kunihiko_Yuyama.png/revision/latest?path-prefix=en", source="Nintendo Wiki (Fandom) File:Kunihiko_Yuyama.png"),
    dict(name="大村祐介", main=True, src="bulba:File:Yusuke_Ohmura.jpg", source="Bulbapedia File:Yusuke_Ohmura.jpg"),
    dict(name="吉田宏信", main=True, src="bulba:File:Hironobu_Yoshida.jpg", source="Bulbapedia File:Hironobu_Yoshida.jpg"),
    dict(name="大谷育江", main=True, src="bulba:File:Ikue_Otani.jpg", source="Bulbapedia File:Ikue_Otani.jpg"),
    dict(name="井部真那", main=True, src="bulba:File:Mana_Ibe.jpg", source="Bulbapedia File:Mana_Ibe.jpg"),
    dict(name="西田敦子", main=True, src="https://static.wikia.nocookie.net/nintendo/images/1/12/Atsuko_Nishida.jpg/revision/latest?path-prefix=en", source="Nintendo Wiki (Fandom) File:Atsuko_Nishida.jpg"),
    dict(name="林原惠美", main=True, src="bulba:File:Megumi_Hayashibara.jpg", source="Bulbapedia File:Megumi_Hayashibara.jpg"),
    dict(name="James Turner", year=2019, main=True, src="bulba:File:James_Turner_2019.jpg", source="Bulbapedia File:James_Turner_2019.jpg"),
    dict(name="菜花健作", year=2018, main=True, src="bulba:File:Kensaku_Nabana_2018.png", source="Bulbapedia File:Kensaku_Nabana_2018.png"),
    dict(name="渡边哲也", main=True, src="bulba:File:Tetsuya_Watanabe.png", source="Bulbapedia File:Tetsuya_Watanabe.png"),
    dict(name="犬山犬子", main=True, src="bulba:File:Inuko_Inuyama.jpg", source="Bulbapedia File:Inuko_Inuyama.jpg"),
    dict(name="松本梨香", main=True, src="bulba:File:Rica_Matsumoto.jpg", source="Bulbapedia File:Rica_Matsumoto.jpg"),
    dict(name="松岛贤二", main=True, src="bulba:File:Kenji_Matsushima.jpg", source="Bulbapedia File:Kenji_Matsushima.jpg"),
    dict(name="足立美奈子", main=True, src="bulba:File:Minako_Adachi.png", source="Bulbapedia File:Minako_Adachi.png"),
    dict(name="宇都宫崇人", main=True, src="bulba:File:Takato_Utsunomiya.png", source="Bulbapedia File:Takato_Utsunomiya.png"),
    dict(name="岩尾和昌", src="bulba:File:Kazumasa_Iwao.png", source="Bulbapedia File:Kazumasa_Iwao.png"),
    dict(name="前泽圭一", main=True, box=(215, 80, 130, 150), src="https://static.wikia.nocookie.net/nintendo/images/0/06/Keiichi_Maezawa.jpg/revision/latest?path-prefix=en", source="Nintendo Wiki (Fandom) File:Keiichi_Maezawa.jpg"),
    dict(name="横井军平", main=True, src="https://static.wikia.nocookie.net/nintendo/images/3/36/Gunpei_Yokoi.jpg/revision/latest?path-prefix=en", source="Nintendo Wiki (Fandom) File:Gunpei_Yokoi.jpg"),
    dict(name="小幡敏宏", main=True, src="https://static.wikia.nocookie.net/nintendo/images/9/9a/Toshihiro_Obata.jpg/revision/latest?path-prefix=en", source="Nintendo Wiki (Fandom) File:Toshihiro_Obata.jpg"),
    dict(name="森本茂树", main=True, src="https://static.wikia.nocookie.net/nintendo/images/8/89/Shigeki_Morimoto-0.jpg/revision/latest?path-prefix=en", source="Nintendo Wiki (Fandom) File:Shigeki_Morimoto-0.jpg"),
    dict(name="一之濑刚", src="https://static.wikia.nocookie.net/nintendo/images/6/67/Go_Ichinose.png/revision/latest?path-prefix=en", source="Nintendo Wiki (Fandom) File:Go_Ichinose.png"),
    dict(name="景山将太", src="https://static.wikia.nocookie.net/nintendo/images/a/ab/Shota_Kageyama.jpg/revision/latest?path-prefix=en", source="Nintendo Wiki (Fandom) File:Shota_Kageyama.jpg"),
    # Wikimedia Commons, with the licence and author the file page gives
    dict(name="市村正亲", year=2018, main=True, src='commons:File:Ichimura Masachika from "The Man Who Invented Christmas" at Opening Ceremony of the Tokyo International Film Festival 2018 (45619249711).jpg'),
    dict(name="宫本茂", year=2015, main=True, src="commons:File:Shigeru Miyamoto 20150610 (cropped).jpg"),
    dict(name="三木真一郎", main=True, src="commons:File:Shin-ichiro Miki.jpg"),
    dict(name="三枝成彰", year=2010, main=True, src="commons:File:Shigeaki Saegusa 20100124 1.jpg"),
    dict(name="木村KAELA", year=2014, main=True, src="commons:File:Kaela Kimura MTV VMAJ 2014.jpg"),
    dict(name="橘庆太", year=2020, main=True, src="commons:File:Keita Tachibana SOS47 20201222.jpg"),
    dict(name="小林幸子", year=2017, main=True, src="commons:File:Sachiko Kobayashi 2017 (35361318945).jpg"),
    # 2026-09-17: interview photos with the person named in the caption (or, for CGWORLD, the photo that follows the name heading on the page)
    dict(name="尾上将之", year=2019, main=True, src=_IA + "2019-05-09-interview-vgc-gamefreak-gear-project/onoue.webp", source="VGC 2019-05-09 GAME FREAK 专访：程序员兼总监 尾上将之", post="2019-05-09-interview-vgc-gamefreak-gear-project"),
    dict(name="尾上将之", year=2017, src=_IA + "2017-07-03-interview-denfami-ohmori-onoue-gamefreak-heritage/denfami_ohmori_63.webp", source="電ファミニコゲーマー 2017-07-03 新世代に訊く 大森滋・尾上将之（_062）", post="2017-07-03-interview-denfami-ohmori-onoue-gamefreak-heritage"),
    dict(name="大洞翔一", year=2020, main=True, src=_IA + "2020-03-01-interview-tpc-business-professionals/career_cont3_topimg.webp", source="株式会社ポケモン 採用情報 2020「Business Professionals」大洞翔一", post="2020-03-01-interview-tpc-business-professionals"),
    dict(name="森彰人", year=2010, main=True, src=_IA + "2010-03-31-interview-pokemon-com-hgss-masuda-morimoto/mori.jpg", source="Pokemon.com 2010-03-31 HGSS 开发者访谈 森彰人（Programming Lead）", post="2010-03-31-interview-pokemon-com-hgss-masuda-morimoto"),
    dict(name="江上周作", year=2016, main=True, src=_IA + "2016-09-30-interview-gnn-pokemon-go-tokyo-roundtable/0001446177.JPG", source="GNN 2016-09-30 Pokémon GO 东京圆桌：The Pokémon Company 江上周作", post="2016-09-30-interview-gnn-pokemon-go-tokyo-roundtable"),
    dict(name="河合敬一", year=2016, main=True, src=_IA + "2016-09-30-interview-gnn-pokemon-go-tokyo-roundtable/0001446182.JPG", source="GNN 2016-09-30 Pokémon GO 东京圆桌：Niantic 产品本部长 河合敬一", post="2016-09-30-interview-gnn-pokemon-go-tokyo-roundtable"),
    dict(name="野村达雄", year=2016, main=True, src=_IA + "2016-09-30-interview-gnn-pokemon-go-tokyo-roundtable/0001446176.JPG", source="GNN 2016-09-30 Pokémon GO 东京圆桌：Niantic 野村达雄", post="2016-09-30-interview-gnn-pokemon-go-tokyo-roundtable"),
    dict(name="田中宏和", year=2021, main=True, src=_IA + "2020-11-08-interview-creatures-25th-ishihara-tanaka/sec03_img02.png", source="Creatures 公司史特别访谈 2021：田中宏和（代表取締役会長／社長）", post="2021-11-08-interview-creatures-history-special-ishihara-tanaka"),
    dict(name="氏家淳子", year=2017, main=True, src=_IA + "2017-07-15-interview-cgworld-creatures-3d-character-life/creatures_cg_creatures_01.webp", source="CGWORLD 2017-07 クリーチャーズ 取材写真（氏家淳子氏 见出し后）", post="2017-07-15-interview-cgworld-creatures-3d-character-life"),
    dict(name="中广健吾", year=2017, main=True, src=_IA + "2017-07-15-interview-cgworld-creatures-3d-character-life/creatures_cg_creatures_02.webp", source="CGWORLD 2017-07 クリーチャーズ 取材写真（中廣健吾氏 见出し后）", post="2017-07-15-interview-cgworld-creatures-3d-character-life"),
    dict(name="畠祐贵", year=2017, main=True, src=_IA + "2017-07-15-interview-cgworld-creatures-3d-character-life/creatures_cg_creatures_03.webp", source="CGWORLD 2017-07 クリーチャーズ 取材写真（畠 祐貴氏 见出し后）", post="2017-07-15-interview-cgworld-creatures-3d-character-life"),
    dict(name="冈崎体育", main=True, src="bulba:File:Taiiku Okazaki.png", source="Bulbagarden Archives"),
    dict(name="川内丸武史", year=2009, main=True, src=_IA + "2009-03-24-interview-g4tv-platinum-masuda-kawachimaru/01_photo_1.webp", box=(330, 30, 130, 140), source="G4TV 2009-03-24 白金专访：增田顺一（左）与川内丸武史（右）· 摄影 Raymond Padilla", post="2009-03-24-interview-g4tv-platinum-masuda-kawachimaru"),
    # 2026-09-17 第五批：另一会话占着的帖子补图后新收的个人照（2014 领导层访谈的名片式照片、N.O.M 2001 卡片e）
    dict(name="河本拓", year=2014, main=True, src=_IA + "2014-05-01-interview-tpc-leaders-challenge/001.jpg", source="株式会社ポケモン 採用情報 2014 リーダーズ（河本拓）", post="2014-05-01-interview-tpc-leaders-challenge"),
    dict(name="福嶋ゆかり", year=2014, main=True, src=_IA + "2014-05-01-interview-tpc-leaders-challenge/003.jpg", source="株式会社ポケモン 採用情報 2014 リーダーズ（福嶋ゆかり）", post="2014-05-01-interview-tpc-leaders-challenge"),
    dict(name="鹿瀬島英介", year=2014, src=_IA + "2014-05-01-interview-tpc-leaders-challenge/002.jpg", source="株式会社ポケモン 採用情報 2014 リーダーズ（鹿瀬島英介）", post="2014-05-01-interview-tpc-leaders-challenge"),
    # 2026-10-21：虎ノ門広告祭 2026《ポケパーク カントー》场次的登壇者官方照（正方形证件照，鹿瀬島换成这张做主头像）
    dict(name="鹿瀬島英介", year=2026, main=True, src=_IA + "2026-10-12-event-toradfes-2026-pokepark-kanto-experience-design/speaker-kasejima.webp", source="虎ノ門広告祭 2026 登壇者紹介（鹿瀬島英介）", post="2026-10-12-event-toradfes-2026-pokepark-kanto-experience-design"),
    dict(name="大野達也", year=2026, main=True, src=_IA + "2026-10-12-event-toradfes-2026-pokepark-kanto-experience-design/speaker-ohno.webp", source="虎ノ門広告祭 2026 登壇者紹介（大野達也）", post="2026-10-12-event-toradfes-2026-pokepark-kanto-experience-design"),
    dict(name="小暮菜月", year=2026, main=True, src=_IA + "2026-10-12-event-toradfes-2026-pokepark-kanto-experience-design/speaker-kogure.webp", source="虎ノ門広告祭 2026 登壇者紹介（小暮菜月）", post="2026-10-12-event-toradfes-2026-pokepark-kanto-experience-design"),
    dict(name="本山敬一", year=2026, main=True, src=_IA + "2026-10-12-event-toradfes-2026-pokepark-kanto-experience-design/speaker-motoyama.jpg", source="虎ノ門広告祭 2026 登壇者紹介（本山敬一）", post="2026-10-12-event-toradfes-2026-pokepark-kanto-experience-design"),
    dict(name="赤羽卓美", year=2001, main=True, src=_IA + "2001-11-01-interview-nom-2001-pokemon-card-e-creatures/001.jpg", source="N.O.M 2001-11 ポケモンカードe 開発者インタビュー（赤羽卓美さん）", post="2001-11-01-interview-nom-2001-pokemon-card-e-creatures"),
    # 2026-09-17 第四批：N.O.M 2002-11 RS 特集重导后页上的三张职员照（增田头歪着，取左侧脸）
    dict(name="增田顺一", year=2002, src=_IA + "nom-0211-rs-2002/b_masu.jpg", source="N.O.M 2002-11 開発者よりみなさまへのメッセージ（増田順一さん）", post="2002-11-01-interview-nom-2002-ruby-sapphire-staff-messages"),
    dict(name="杉森建", year=2002, src=_IA + "nom-0211-rs-2002/b_sugi.jpg", source="N.O.M 2002-11 開発者よりみなさまへのメッセージ（杉森建さん）", post="2002-11-01-interview-nom-2002-ruby-sapphire-staff-messages"),
    dict(name="石原恒和", year=2002, src=_IA + "nom-0211-rs-2002/b_ishi.jpg", source="N.O.M 2002-11 開発者よりみなさまへのメッセージ（石原恒和さん）", post="2002-11-01-interview-nom-2002-ruby-sapphire-staff-messages"),
    # 2026-09-17 第三批：augment-images 补进访谈的照片里点名受访者的（联系表人眼确认；青年座谈会三人按"5年後の目標"各段的说话人对上）
    dict(name="三浦昌幸", year=2001, main=True, src=_IA + "2001-11-01-interview-nom-2001-pokemon-mini-developers/001.jpg", source="N.O.M 2001-11 ポケモンミニ開発者インタビュー（三浦昌幸さん）", post="2001-11-01-interview-nom-2001-pokemon-mini-developers"),
    dict(name="久須美龍太", year=2001, main=True, src=_IA + "2001-11-01-interview-nom-2001-pokemon-mini-developers/002.jpg", source="N.O.M 2001-11 ポケモンミニ開発者インタビュー（久須美龍太さん）", post="2001-11-01-interview-nom-2001-pokemon-mini-developers"),
    dict(name="久保雅一", year=2000, src=_IA + "2000-06-01-interview-nom-2000-kubo-masakazu-pokemon-hit/001.jpg", source="N.O.M 2000-06 小学館 久保雅一さん", post="2000-06-01-interview-nom-2000-kubo-masakazu-pokemon-hit"),
    dict(name="石原恒和", year=2001, src=_IA + "2001-11-01-interview-nom-2001-ishihara-tsunekazu-pokemon-world/001.jpg", source="N.O.M 2001-11 石原恒和氏", post="2001-11-01-interview-nom-2001-ishihara-tsunekazu-pokemon-world"),
    dict(name="增田顺一", year=2013, src=_IA + "2013-11-16-interview-famitsu-xy-music-fanmeeting-masuda-kageyama/001.webp", source="ファミ通 2013-11-16 XY 音楽ファンミーティング 増田順一氏", post="2013-11-16-interview-famitsu-xy-music-fanmeeting-masuda-kageyama"),
    dict(name="石原恒和", year=2018, src=_IA + "2018-06-08-interview-denfaminicogamer-pokemon-go-miracle/011.webp", source="電ファミニコゲーマー 2018-06-08 ポケモン GO 座談会 石原恒和氏（DSC1438）", post="2018-06-08-interview-denfaminicogamer-pokemon-go-miracle"),
    dict(name="川岛优志", year=2018, main=True, src=_IA + "2018-06-08-interview-denfaminicogamer-pokemon-go-miracle/012.webp", source="電ファミニコゲーマー 2018-06-08 ポケモン GO 座談会 川島優志氏（DSC1458）", post="2018-06-08-interview-denfaminicogamer-pokemon-go-miracle"),
    dict(name="增田顺一", year=2018, src=_IA + "2018-06-08-interview-denfaminicogamer-pokemon-go-miracle/003.webp", source="電ファミニコゲーマー 2018-06-08 ポケモン GO 座談会 増田順一氏（DSC1430）", post="2018-06-08-interview-denfaminicogamer-pokemon-go-miracle"),
    dict(name="大奈路まりな", year=2014, main=True, src=_IA + "2014-05-01-interview-tpc-youth-roundtable/001.jpg", source="株式会社ポケモン 採用情報 2014 若手座談会（catch_img1）", post="2014-05-01-interview-tpc-youth-roundtable"),
    dict(name="菅野隼人", year=2014, main=True, src=_IA + "2014-05-01-interview-tpc-youth-roundtable/006.jpg", source="株式会社ポケモン 採用情報 2014 若手座談会「ポケモン→現実世界へ」（goal_img2）", post="2014-05-01-interview-tpc-youth-roundtable"),
    dict(name="古谷翔", year=2014, main=True, src=_IA + "2014-05-01-interview-tpc-youth-roundtable/004.jpg", source="株式会社ポケモン 採用情報 2014 若手座談会（catch_img5）", post="2014-05-01-interview-tpc-youth-roundtable"),
    # 2026-09-17 第二批：按访谈逐篇核对的照片（联系表人眼确认；多人合影按左右/三等分取人脸），post 绑定到该篇，卡片就用它
    dict(name="一之濑刚", year=2014, src=_IA + "2014-10-31-interview-2083-gamefreak-sound-team-red-green-to-oras/contentsTitle_solitiba.webp", source="2014-10-31-interview-2083-gamefreak-sound-team-red-green-to-oras · 特别篇：祝贺荣获日本游戏大赏 2014 特别奖！一之濑刚访谈《纸牌跑马》", post="2014-10-31-interview-2083-gamefreak-sound-team-red-green-to-oras"),
    # SPOnG's page carries no captions; the old importer's "增田顺一受访照片" on spong_02 (= 002.jpg) was the
    # writer with the starter costumes. 001.jpg is the two interviewees (checked against the 2010/2011 crops)
    dict(name="增田顺一", year=2011, src=_IA + "2011-03-04-interview-spong-bw-launch-masuda-sugimori/001.jpg", region="left", source="SPOnG 2011-03-04 伦敦首发夜专访：增田顺一（左）与杉森建（右）", post="2011-03-04-interview-spong-bw-launch-masuda-sugimori"),
    dict(name="增田顺一", year=2017, src=_IA + "2017-09-05-interview-gigazine-gamefreak-sketches-masuda/s01.webp", source="2017-09-05-interview-gigazine-gamefreak-sketches-masuda · 增田顺一谈及早期档案管理：在传真与纸质办公的红绿时代，从未想过未来会向公众展示这些草稿。 增田顺一受访微笑", post="2017-09-05-interview-gigazine-gamefreak-sketches-masuda"),
    dict(name="增田顺一", year=2000, src=_IA + "2000-07-01-interview-nom-genesis-gamefreak/masuda.jpg", source="2000-07-01-interview-nom-genesis-gamefreak · 增田顺一（董事・开发部长）：负责总监、游戏设计、音乐、程序。在《红／绿》中负责音乐、程序。目前负责几乎所有企划和整体总监", post="2000-07-01-interview-nom-genesis-gamefreak"),
    dict(name="增田顺一", year=2000, src=_IA + "2000-07-01-interview-nom-gold-silver-gamefreak/m074.jpg", source="2000-07-01-interview-nom-gold-silver-gamefreak · 增田顺一（董事・开发部长）：追求彻底的执着与人人皆可享受的趣味性，畅谈制作超越宝可梦的全新游戏的抱负。 增田顺一谈 Ga", post="2000-07-01-interview-nom-gold-silver-gamefreak"),
    dict(name="增田顺一", year=2006, src=_IA + "2006-10-01-interview-nom-dp-ishihara-masuda-sugimori/h_ph_2.jpg", source="2006-10-01-interview-nom-dp-ishihara-masuda-sugimori · 增田顺一（株式会社GAME FREAK 董事·开发部长／总监）：继红蓝宝石后再次执掌正作总监，负责神奥世界观、DS双屏系", post="2006-10-01-interview-nom-dp-ishihara-masuda-sugimori"),
    # the N.O.M 2006 group shot ph_73 stands 杉森 (glasses) / 増田 / 石原 left to right - not in the caption's order;
    # the three take their name-captioned single portraits h_ph_1..3 instead (rows further down)
    dict(name="增田顺一", year=2010, src=_IA + "2010-03-31-interview-pokemon-com-hgss-masuda-morimoto/masuda.jpg", source="2010-03-31-interview-pokemon-com-hgss-masuda-morimoto · 增田顺一（Junichi Masuda，制作总监 / Director） 增田顺一（Junichi Masuda，制作总", post="2010-03-31-interview-pokemon-com-hgss-masuda-morimoto"),
    dict(name="增田顺一", year=2013, src=_IA + "2013-09-21-interview-nintendolife-2013-xy/001.webp", source="2013-09-21-interview-nintendolife-2013-xy · Junichi Masuda", post="2013-09-21-interview-nintendolife-2013-xy"),
    dict(name="增田顺一", year=2013, src=_IA + "2013-11-16-interview-4gamer-xy-music-fanmeeting-masuda-kageyama/002.jpg", source="2013-11-16-interview-4gamer-xy-music-fanmeeting-masuda-kageyama · 宝可梦XY总监增田顺一氏。除担任游戏总指挥外，还深度参与作曲", post="2013-11-16-interview-4gamer-xy-music-fanmeeting-masuda-kageyama"),
    dict(name="岩尾和昌", year=2018, src=_IA + "2018-05-15-interview-famitsu-usum-fanmeeting-masuda-battle-music/011_y_5af906045dcd7.webp", region="mid3", source="2018-05-15-interview-famitsu-usum-fanmeeting-masuda-battle-music · 增田顺一详解为何《宝可梦》系列从不出现“Now Loading”读盘黑屏 增田顺一详解为何《宝可梦》系列从不出现“Now", post="2018-05-15-interview-famitsu-usum-fanmeeting-masuda-battle-music"),
    dict(name="增田顺一", year=2018, src=_IA + "2018-05-15-interview-famitsu-usum-fanmeeting-masuda-battle-music/011_y_5af906045dcd7.webp", region="right3", source="2018-05-15-interview-famitsu-usum-fanmeeting-masuda-battle-music · 增田顺一详解为何《宝可梦》系列从不出现“Now Loading”读盘黑屏 增田顺一详解为何《宝可梦》系列从不出现“Now", post="2018-05-15-interview-famitsu-usum-fanmeeting-masuda-battle-music"),
    dict(name="菜花健作", year=2018, src=_IA + "2018-10-26-interview-eurogamer-masuda-nabana-lets-go/eurogamer_letsgo_03_gf01.webp", region="left", source="2018-10-26-interview-eurogamer-masuda-nabana-lets-go · Director Junichi Masuda und 3D Map Design Leader Kensaku Nab", post="2018-10-26-interview-eurogamer-masuda-nabana-lets-go"),
    dict(name="增田顺一", year=2018, src=_IA + "2018-10-26-interview-eurogamer-masuda-nabana-lets-go/eurogamer_letsgo_03_gf01.webp", region="right", source="2018-10-26-interview-eurogamer-masuda-nabana-lets-go · Director Junichi Masuda und 3D Map Design Leader Kensaku Nab", post="2018-10-26-interview-eurogamer-masuda-nabana-lets-go"),
    dict(name="大森滋", year=2019, src=_IA + "2019-10-24-interview-polygon-2019-swsh/001.jpg", region="left", source="2019-10-24-interview-polygon-2019-swsh · Shigeru Ohmori (left) and Junichi Masuda (right) Shigeru Ohm", post="2019-10-24-interview-polygon-2019-swsh"),
    dict(name="增田顺一", year=2019, src=_IA + "2019-10-24-interview-polygon-2019-swsh/001.jpg", region="right", source="2019-10-24-interview-polygon-2019-swsh · Shigeru Ohmori (left) and Junichi Masuda (right) Shigeru Ohm", post="2019-10-24-interview-polygon-2019-swsh"),
    dict(name="增田顺一", year=2019, src=_IA + "2019-11-12-interview-4gamer-sword-shield-ohmori-masuda-strongest/003.jpg", source="2019-11-12-interview-4gamer-sword-shield-ohmori-masuda-strongest · 《宝可梦 剑·盾》制作人 增田顺一（Junichi Masuda） Game Freak 制作人增田顺一", post="2019-11-12-interview-4gamer-sword-shield-ohmori-masuda-strongest"),
    dict(name="大森滋", year=2016, src=_IA + "2016-09-06-interview-pokemoncojp-2016-ohmori-sm/001.webp", source="2016-09-06-interview-pokemoncojp-2016-ohmori-sm · ディレクター・大森滋氏が語る、2つのソフトに込めた想いとは？", post="2016-09-06-interview-pokemoncojp-2016-ohmori-sm"),
    dict(name="大森滋", year=2010, src=_IA + "2010-03-31-interview-pokemon-com-hgss-masuda-morimoto/ohmori.jpg", source="2010-03-31-interview-pokemon-com-hgss-masuda-morimoto · 大森滋（Shigeru Ohmori，策划·游戏设计 / Planner） 大森滋（Shigeru Ohmori，策划·", post="2010-03-31-interview-pokemon-com-hgss-masuda-morimoto"),
    dict(name="大森滋", year=2019, src=_IA + "2019-11-12-interview-4gamer-sword-shield-ohmori-masuda-strongest/002.jpg", source="2019-11-12-interview-4gamer-sword-shield-ohmori-masuda-strongest · 《宝可梦 剑·盾》总监 大森滋（Shigeru Ohmori） Game Freak 游戏总监大森滋", post="2019-11-12-interview-4gamer-sword-shield-ohmori-masuda-strongest"),
    dict(name="宇都宫崇人", year=2016, src=_IA + "2016-08-25-interview-nikkei-utsunomiya-pokemon-go/nikkei_go_p1_p1.webp", source="2016-08-25-interview-nikkei-utsunomiya-pokemon-go · 宝可梦的宇都宫崇人专务执行董事。兼任统管游戏软件《宝可梦》系列开发的开发本部长，在Pokémon GO中也从最初就作为日", post="2016-08-25-interview-nikkei-utsunomiya-pokemon-go"),
    dict(name="宇都宫崇人", year=2023, src=_IA + "2023-11-20-interview-guardian-pokemon-chief-utsunomiya-hundreds-of-years/utsunomiya_portrait.webp", source="2023-11-20-interview-guardian-pokemon-chief-utsunomiya-hundreds-of-years · Takato Utsunomiya, COO of The Pokémon Company.（株式会社宝可梦代表取缔役首", post="2023-11-20-interview-guardian-pokemon-chief-utsunomiya-hundreds-of-years"),
    dict(name="宇都宫崇人", year=2024, src=_IA + "2024-11-20-interview-famitsu-pokemon-sleep-1st-anniversary-utsunomiya-nakahata/005.webp", source="2024-11-20-interview-famitsu-pokemon-sleep-1st-anniversary-utsunomiya-nakahata · 宇都宫崇人 COO 谈及从《Ingress》《Pokémon GO》到生活健康题材的演进 宇都宫崇人 COO 谈及从《I", post="2024-11-20-interview-famitsu-pokemon-sleep-1st-anniversary-utsunomiya-nakahata"),
    dict(name="富江慎一郎", year=2012, src=_IA + "2012-11-22-interview-iwata-asks-gates-to-infinity-chapter-2/photo5.jpg", source="2012-11-22-interview-iwata-asks-gates-to-infinity-chapter-2-system-drama · 富江 慎一郎（株式会社Spike Chunsoft 总监／剧本） 富江慎一郎肖像", post="2012-11-22-interview-iwata-asks-gates-to-infinity-chapter-2-system-drama"),
    dict(name="米谷由贵", year=2023, src=_IA + "2023-04-20-interview-cgworld-2023-sv-making-2/004.webp", region="left3", source="2023-04-20-interview-cgworld-2023-sv-making-2 · 左から、米谷由貴さん（アートチームサブマネージャー）、小野寺 瞬さん（アートチームマネージャー）、深谷 卓さん（アートチ", post="2023-04-20-interview-cgworld-2023-sv-making-2"),
    dict(name="小野寺瞬", year=2023, src=_IA + "2023-04-20-interview-cgworld-2023-sv-making-2/004.webp", region="mid3", source="2023-04-20-interview-cgworld-2023-sv-making-2 · 左から、米谷由貴さん（アートチームサブマネージャー）、小野寺 瞬さん（アートチームマネージャー）、深谷 卓さん（アートチ", post="2023-04-20-interview-cgworld-2023-sv-making-2"),
    dict(name="深谷卓", year=2023, src=_IA + "2023-04-20-interview-cgworld-2023-sv-making-2/004.webp", region="right3", source="2023-04-20-interview-cgworld-2023-sv-making-2 · 左から、米谷由貴さん（アートチームサブマネージャー）、小野寺 瞬さん（アートチームマネージャー）、深谷 卓さん（アートチ", post="2023-04-20-interview-cgworld-2023-sv-making-2"),
    dict(name="景山将太", year=2010, src=_IA + "2015-11-20-interview-steinberg-gamefreak-sound-cubase/studio1.jpg", source="2010-11-20-interview-steinberg-gamefreak-sound-cubase · 景山将太的个人 DAW 编曲工作台：运行着最新版的 Cubase 工程。 编曲工作台实况", post="2010-11-20-interview-steinberg-gamefreak-sound-cubase"),
    dict(name="景山将太", year=2013, src=_IA + "2013-11-16-interview-4gamer-xy-music-fanmeeting-masuda-kageyama/003.jpg", source="2013-11-16-interview-4gamer-xy-music-fanmeeting-masuda-kageyama · 宝可梦XY音响总监景山将太氏。自心金／魂银起参与，统筹本作音乐", post="2013-11-16-interview-4gamer-xy-music-fanmeeting-masuda-kageyama"),
    dict(name="杉森建", year=2000, src=_IA + "2000-07-01-interview-nom-genesis-gamefreak/sugimori.jpg", source="2000-07-01-interview-nom-genesis-gamefreak · 杉森建（董事・艺术总监）：负责角色设计、背景等所有图形相关工作。 杉森建肖像（2000年）", post="2000-07-01-interview-nom-genesis-gamefreak"),
    dict(name="杉森建", year=2000, src=_IA + "2000-07-01-interview-nom-gold-silver-gamefreak/m080.jpg", source="2000-07-01-interview-nom-gold-silver-gamefreak · 杉森建（董事・艺术总监）：充分发挥Game Boy Color的表现力，追求能够激发宝可梦全新魅力的图形表现。 杉森建谈", post="2000-07-01-interview-nom-gold-silver-gamefreak"),
    dict(name="杉森建", year=2006, src=_IA + "2006-10-01-interview-nom-dp-ishihara-masuda-sugimori/h_ph_3.jpg", source="2006-10-01-interview-nom-dp-ishihara-masuda-sugimori · 杉森建（株式会社GAME FREAK 董事·艺术总监）：统领美术团队，负责新宝可梦生态构想、主角与登场人物设计、以及世界", post="2006-10-01-interview-nom-dp-ishihara-masuda-sugimori"),
    dict(name="杉森建", year=2013, src=_IA + "2013-10-08-interview-4gamer-2013-solitiba/006.webp", source="2013-10-08-interview-4gamer-2013-solitiba · 画像ギャラリー No.010のサムネイル画像 / ゲーム制作集団「ゲームフリーク」が試みる“原点回帰”という挑戦――初の", post="2013-10-08-interview-4gamer-2013-solitiba"),
    dict(name="渡边哲也", year=2013, src=_IA + "2013-10-08-interview-4gamer-2013-solitiba/005.webp", source="2013-10-08-interview-4gamer-2013-solitiba · 画像ギャラリー No.017のサムネイル画像 / ゲーム制作集団「ゲームフリーク」が試みる“原点回帰”という挑戦――初の", post="2013-10-08-interview-4gamer-2013-solitiba"),
    dict(name="松岛贤二", year=2010, src=_IA + "2010-03-31-interview-pokemon-com-hgss-masuda-morimoto/matsushima.jpg", source="2010-03-31-interview-pokemon-com-hgss-masuda-morimoto · 松岛贤二（Kenji Matsushima，策划 / Planner） 松岛贤二（Kenji Matsushima，策划", post="2010-03-31-interview-pokemon-com-hgss-masuda-morimoto"),
    dict(name="森本茂树", year=2000, src=_IA + "2000-07-01-interview-nom-genesis-gamefreak/morimoto.jpg", source="2000-07-01-interview-nom-genesis-gamefreak · 森本茂树（程序员・策划）：负责程序、策划。在宝可梦中主要担任战斗程序。 森本茂树肖像（2000年）", post="2000-07-01-interview-nom-genesis-gamefreak"),
    dict(name="森本茂树", year=2010, src=_IA + "2010-03-31-interview-pokemon-com-hgss-masuda-morimoto/morimoto.jpg", source="2010-03-31-interview-pokemon-com-hgss-masuda-morimoto · 森本茂树（Shigeki Morimoto，游戏总监 / Game Director） 森本茂树（Shigeki Mor", post="2010-03-31-interview-pokemon-com-hgss-masuda-morimoto"),
    dict(name="海野隆雄", year=2010, src=_IA + "2010-03-31-interview-pokemon-com-hgss-masuda-morimoto/unno.jpg", source="2010-03-31-interview-pokemon-com-hgss-masuda-morimoto · 海野隆雄（Takao Unno，艺术总监 / Art Director） 海野隆雄（Takao Unno，艺术总监 / ", post="2010-03-31-interview-pokemon-com-hgss-masuda-morimoto"),
    dict(name="渡边哲也", year=2000, src=_IA + "2000-07-01-interview-nom-genesis-gamefreak/watanabe.jpg", source="2000-07-01-interview-nom-genesis-gamefreak · 渡边哲也（程序员）：在《红／绿》中负责演出方面的程序，在《金／银》中负责系统程序及声音驱动等。 渡边哲也肖像（2000年", post="2000-07-01-interview-nom-genesis-gamefreak"),
    dict(name="渡边哲也", year=2000, src=_IA + "2000-07-01-interview-nom-gold-silver-gamefreak/m031.jpg", source="2000-07-01-interview-nom-gold-silver-gamefreak · 渡边哲也（程序员）：当初连爆发式走红这种事都做梦也不敢想，只是在一味追求自己所喜爱的东西——他如此说道。 渡边哲也谈最初", post="2000-07-01-interview-nom-gold-silver-gamefreak"),
    dict(name="石原恒和", year=2010, src=_IA + "2010-05-12-interview-wedge-ishihara-pokemon-disney/wedge_p1_img_ed555d907b966ee061416ad1d79f686949592.jpg", source="2010-05-12-interview-wedge-ishihara-pokemon-disney · 石原恒和（宝可梦公司代表取缔役社长）：手持初代iPad接受WEDGE专访，探讨横跨15年的世界级商业奇迹。 石原恒和受访", post="2010-05-12-interview-wedge-ishihara-pokemon-disney"),
    dict(name="石原恒和", year=2020, src=_IA + "2020-12-21-interview-nikkei-ishihara-go-boardgames/ishihara_nikkei_portrait.jpg", source="2020-12-21-interview-nikkei-ishihara-go-boardgames · 株式会社宝可梦代表取缔役社长石原恒和 / Tsunekazu Ishihara, President and CEO o", post="2020-12-21-interview-nikkei-ishihara-go-boardgames"),
    dict(name="石原恒和", year=2006, src=_IA + "2006-10-01-interview-nom-dp-ishihara-masuda-sugimori/h_ph_1.jpg", source="2006-10-01-interview-nom-dp-ishihara-masuda-sugimori · 石原恒和（株式会社宝可梦 代表取缔役社长／制作人）：统筹宝可梦品牌的整体战略规划，在《钻石·珍珠》中作为制作人把控硬件联", post="2006-10-01-interview-nom-dp-ishihara-masuda-sugimori"),
    dict(name="石原恒和", year=2011, src=_IA + "2011-08-04-interview-iwata-asks-super-pokemon-rumble-chapter-1/photo1.jpg", source="2011-08-04-interview-iwata-asks-super-pokemon-rumble-chapter-1-even-my-wife · 石原 恒和（株式会社宝可梦 代表取缔役社长） 石原恒和肖像", post="2011-08-04-interview-iwata-asks-super-pokemon-rumble-chapter-1-even-my-wife"),
    dict(name="石原恒和", year=2012, src=_IA + "2012-11-22-interview-iwata-asks-gates-to-infinity-chapter-2/photo7.jpg", source="2012-11-22-interview-iwata-asks-gates-to-infinity-chapter-2-system-drama · 石原 恒和（株式会社宝可梦 代表取缔役社长） 石原恒和肖像", post="2012-11-22-interview-iwata-asks-gates-to-infinity-chapter-2-system-drama"),
    dict(name="石原恒和", year=2021, src=_IA + "2020-11-08-interview-creatures-25th-ishihara-tanaka/sec02_img02.png", source="2021-11-08-interview-creatures-history-special-ishihara-tanaka · 石原恒和（Tsunekazu Ishihara）：株式会社 The Pokémon Company 代表取缔役社长、株式", post="2021-11-08-interview-creatures-history-special-ishihara-tanaka"),
    dict(name="菜花健作", year=2019, src=_IA + "2019-11-20-interview-cit-kensaku-nabana-robotics/c8856789ec11ab8b1013037cef6929f9-300x225.webp", source="2019-11-20-interview-cit-kensaku-nabana-robotics · 名花健作入职 GAME FREAK 后的工作环境与 3DCG 开发工作流 / Kensaku Nabana's crea", post="2019-11-20-interview-cit-kensaku-nabana-robotics"),
    dict(name="西野弘二", year=2000, src=_IA + "2000-07-01-interview-nom-genesis-gamefreak/nishino.jpg", source="2000-07-01-interview-nom-genesis-gamefreak · 西野弘二（策划）：负责企划、数据管理。负责宝可梦出现率的设定以及世界观设定。 西野弘二肖像（2000年）", post="2000-07-01-interview-nom-genesis-gamefreak"),
    dict(name="西野弘二", year=2000, src=_IA + "2000-07-01-interview-nom-gold-silver-gamefreak/m040.jpg", source="2000-07-01-interview-nom-gold-silver-gamefreak · 西野弘二（策划）：不仅构建了地图上的生息分布与出现率，还构筑了每位训练家的隐藏设定与成长谱系。 西野弘二谈训练家职业与内", post="2000-07-01-interview-nom-gold-silver-gamefreak"),
    dict(name="长畑成一郎", year=2012, src=_IA + "2012-11-22-interview-iwata-asks-gates-to-infinity-chapter-2/photo6.jpg", source="2012-11-22-interview-iwata-asks-gates-to-infinity-chapter-2-system-drama · 长畑 成一郎（株式会社Spike Chunsoft 开发制作人） 长畑成一郎肖像", post="2012-11-22-interview-iwata-asks-gates-to-infinity-chapter-2-system-drama"),
    # 2026-10-01 访谈卡抠图和人物库互验后补的 14 张：图注点名，且和本人别处已核对的头像比脸一致（OpenCV SFace 余弦 0.62–0.92）；
    # 社長が訊く 的照片紧跟在所拍之人的发言框之后（见上），CGWORLD 是 ▲ 单人图注
    dict(name="Alfredo Spadafina", year=2026, src=_IA + "2026-09-17-interview-cgworld-2026-cedec-pkmnza/001.webp", source="CGWORLD.jp 2026-09-17 CEDEC 2026 講演レポート（2）Alfredo Spadafina", post="2026-09-17-interview-cgworld-2026-cedec-pkmnza"),
    dict(name="前泽圭一", year=2026, src=_IA + "2026-09-17-interview-cgworld-2026-cedec-pkmnza/011.webp", source="CGWORLD.jp 2026-09-17 CEDEC 2026 講演レポート（2）前澤圭一", post="2026-09-17-interview-cgworld-2026-cedec-pkmnza"),
    dict(name="赤木达也", year=2026, src=_IA + "2026-09-17-interview-cgworld-2026-cedec-pkmnza/008.webp", source="CGWORLD.jp 2026-09-17 CEDEC 2026 講演レポート（2）赤木達也", post="2026-09-17-interview-cgworld-2026-cedec-pkmnza"),
    dict(name="增田顺一", year=2019, src=_IA + "2019-10-24-interview-vg247-2019-swsh/002.webp", source="VG247 2019-10-24 Pokémon Sword & Shield interview（Junichi Masuda）", post="2019-10-24-interview-vg247-2019-swsh"),
    dict(name="岩田聪", year=2011, src=_IA + "2011-06-16-interview-iwata-asks-pokedex-3d-bw-chapter-1/photo5.jpg", source="社長が訊く『ポケモン立体図鑑BW』第1章 photo5", post="2011-06-16-interview-iwata-asks-pokedex-3d-bw-chapter-1-three-minute-download"),
    dict(name="竹内理惠", year=2011, src=_IA + "2011-06-16-interview-iwata-asks-pokedex-3d-bw-chapter-2/photo8.jpg", source="社長が訊く『ポケモン立体図鑑BW』第2章 photo8", post="2011-06-16-interview-iwata-asks-pokedex-3d-bw-chapter-2-pokemon-in-reality"),
    dict(name="小笠原博之", year=2011, src=_IA + "2011-06-16-interview-iwata-asks-pokedex-3d-bw-chapter-2/photo9.jpg", source="社長が訊く『ポケモン立体図鑑BW』第2章 photo9", post="2011-06-16-interview-iwata-asks-pokedex-3d-bw-chapter-2-pokemon-in-reality"),
    dict(name="折本胜则", year=2011, src=_IA + "2011-06-16-interview-iwata-asks-pokedex-3d-bw-chapter-3/photo11.jpg", source="社長が訊く『ポケモン立体図鑑BW』第3章 photo11", post="2011-06-16-interview-iwata-asks-pokedex-3d-bw-chapter-3-obvious-animation"),
    dict(name="石原恒和", year=2011, src=_IA + "2011-06-16-interview-iwata-asks-pokedex-3d-bw-chapter-3/photo12.jpg", source="社長が訊く『ポケモン立体図鑑BW』第3章 photo12", post="2011-06-16-interview-iwata-asks-pokedex-3d-bw-chapter-3-obvious-animation"),
    dict(name="竹内理惠", year=2011, src=_IA + "2011-06-16-interview-iwata-asks-pokedex-3d-bw-chapter-3/photo14.jpg", source="社長が訊く『ポケモン立体図鑑BW』第3章 photo14", post="2011-06-16-interview-iwata-asks-pokedex-3d-bw-chapter-3-obvious-animation"),
    dict(name="岩田聪", year=2011, src=_IA + "2011-06-16-interview-iwata-asks-pokedex-3d-bw-chapter-4/photo17.jpg", source="社長が訊く『ポケモン立体図鑑BW』第4章 photo17", post="2011-06-16-interview-iwata-asks-pokedex-3d-bw-chapter-4-ambition-for-all"),
    dict(name="小泽宗明", year=2011, src=_IA + "2011-08-04-interview-iwata-asks-super-pokemon-rumble-chapter-2/photo7.jpg", source="社長が訊く『スーパーポケモンスクランブル』第2章 photo7", post="2011-08-04-interview-iwata-asks-super-pokemon-rumble-chapter-2-30-billion-combinations"),
    dict(name="松村宪男", year=2011, src=_IA + "2011-08-04-interview-iwata-asks-super-pokemon-rumble-chapter-2/photo8.jpg", source="社長が訊く『スーパーポケモンスクランブル』第2章 photo8", post="2011-08-04-interview-iwata-asks-super-pokemon-rumble-chapter-2-30-billion-combinations"),
    dict(name="小泽宗明", year=2011, src=_IA + "2011-08-04-interview-iwata-asks-super-pokemon-rumble-chapter-3/photo13.jpg", source="社長が訊く『スーパーポケモンスクランブル』第3章 photo13", post="2011-08-04-interview-iwata-asks-super-pokemon-rumble-chapter-3-want-to-play-again"),
    # 2026-10-02 按原页重导的帖子里，图注 / alt 点了名的照片
    dict(name="小泽宗明", year=1999, src=_IA + "1999-02-10-interview-hobonichi-1999-ambrella-ozawa/002.jpg", source="ほぼ日刊イトイ新聞 1999-02-10「樹の上の秘密基地」第3回 · 图 alt「小澤宗明氏」", post="1999-02-10-interview-hobonichi-1999-ambrella-ozawa"),
    dict(name="多和田吏", year=2026, src=_IA + "2026-09-21-interview-drpez-tsukasa-tawada-pokemon-colosseum-genius-sonority/006.jpeg", source="Couch Co-op with Dr. Pez 2026-09-21 · 图注「Tawada in front of a poster for Pokemon XD」", post="2026-09-21-interview-drpez-tsukasa-tawada-pokemon-colosseum-genius-sonority"),
    # 2026-10-17 batch (bookmarks import). Metro's group photo: the man on the screen at the left (video link from Tokyo, glasses) is Ohmori,
    # the one holding the plush is Masuda - the same left/right as the Polygon photo of the same session above; the photo's caption names both.
    dict(name="大森滋", year=2019, src=_IA + "2019-10-24-interview-metro-gamecentral-swsh-masuda-ohmori/001.webp", region="left", source="2019-10-24-interview-metro-gamecentral-swsh-masuda-ohmori · The creators of Pokémon Sword and Shield: Junichi Masuda and Shigeru Ohmori（左：视频连线的大森滋）", post="2019-10-24-interview-metro-gamecentral-swsh-masuda-ohmori"),
    dict(name="增田顺一", year=2019, src=_IA + "2019-10-24-interview-metro-gamecentral-swsh-masuda-ohmori/001.webp", region="right", source="2019-10-24-interview-metro-gamecentral-swsh-masuda-ohmori · The creators of Pokémon Sword and Shield: Junichi Masuda and Shigeru Ohmori（右：增田顺一）", post="2019-10-24-interview-metro-gamecentral-swsh-masuda-ohmori"),
    # GEEQ: the caption under the photo names him (デザインリーダー渡辺敦（ワタナベ アツシ）氏), a single person
    dict(name="渡边敦", year=2023, main=True, src=_IA + "2023-03-24-interview-geeq-creatures-design-leader-watanabe/008.webp", source="IMAGICA GEEQ 2023-03-24 Creatures 设计负责人访谈 · 图注「デザインリーダー渡辺敦（ワタナベ アツシ）氏」", post="2023-03-24-interview-geeq-creatures-design-leader-watanabe"),
    # 産経ニュース 2026-03-26: the caption names him (…と振り返る石原恒和社長)
    dict(name="石原恒和", year=2026, src=_IA + "2026-03-26-interview-sankei-ishihara-pokemon-30th/002.jpg", source="产经新闻 2026-03-26 石原恒和社长访谈 · 图注「…と振り返る石原恒和社長」", post="2026-03-26-interview-sankei-ishihara-pokemon-30th"),
    # 2026-12-11 全站访谈与扫描档案人像大补充（全部经联系表与网格坐标逐张目视核对）
    # 1) Nintendo DREAM 2008年12月号 Vol.176 P.76 底栏五人带名牌彩照（紧贴个人框内裁切，不带边框与名牌文字）
    dict(name="增田顺一", year=2008, box=(215, 1535, 130, 135), src="https://gallery.pokeamice.com/scan-archive/ndream-2008-12-game-freak-interview/pages/p076_gf_interview_p1.jpg", source="Nintendo DREAM 2008年12月号 Vol.176 P.76（プロデューサー 増田順一さん）", post="2008-10-21-scan-ndream-2008-12-game-freak-interview"),
    dict(name="川内丸武史", year=2008, box=(475, 1535, 130, 135), src="https://gallery.pokeamice.com/scan-archive/ndream-2008-12-game-freak-interview/pages/p076_gf_interview_p1.jpg", source="Nintendo DREAM 2008年12月号 Vol.176 P.76（ディレクター 川内丸武史さん）", post="2008-10-21-scan-ndream-2008-12-game-freak-interview"),
    dict(name="太田哲司", year=2008, box=(720, 1535, 130, 135), src="https://gallery.pokeamice.com/scan-archive/ndream-2008-12-game-freak-interview/pages/p076_gf_interview_p1.jpg", source="Nintendo DREAM 2008年12月号 Vol.176 P.76（プランナー 太田哲司さん）", post="2008-10-21-scan-ndream-2008-12-game-freak-interview"),
    dict(name="西野弘二", year=2008, box=(960, 1535, 130, 135), src="https://gallery.pokeamice.com/scan-archive/ndream-2008-12-game-freak-interview/pages/p076_gf_interview_p1.jpg", source="Nintendo DREAM 2008年12月号 Vol.176 P.76（プランナー 西野弘二さん）", post="2008-10-21-scan-ndream-2008-12-game-freak-interview"),
    dict(name="中津井优", year=2008, box=(1215, 1535, 130, 135), src="https://gallery.pokeamice.com/scan-archive/ndream-2008-12-game-freak-interview/pages/p076_gf_interview_p1.jpg", source="Nintendo DREAM 2008年12月号 Vol.176 P.76（プランナー 中津井優さん）", post="2008-10-21-scan-ndream-2008-12-game-freak-interview"),
    # 2) 西野弘二、杉森建、田尻智、中川翔子 跨年代关键肖像补充
    dict(name="西野弘二", year=2013, src=_IA + "2013-05-29-interview-glitterberri-early-concept-art/033.jpg", source="GlitterBerri 2013-05-29 早期概念设定整理 · Game Freak 开发者西野弘二照片", post="2013-05-29-interview-glitterberri-early-concept-art"),
    dict(name="西野弘二", year=2018, src=_IA + "2018-05-02-interview-pokemon-official-pikachu-tanjou-hiwa/002.jpg", source="宝可梦官网 2018-05-02《皮卡丘诞生秘话》西野弘二怀抱皮卡丘玩偶肖像", post="2018-05-02-interview-pokemon-official-pikachu-tanjou-hiwa"),
    dict(name="杉森建", year=2000, src=_IA + "2000-01-01-interview-shmuplations-2000-ken-sugimori/001.webp", source="Shmuplations 2000 杉森建专访肖像照", post="2000-01-01-interview-shmuplations-2000-ken-sugimori"),
    dict(name="杉森建", year=2018, src=_IA + "2018-05-02-interview-pokemon-official-pikachu-tanjou-hiwa/004.webp", source="宝可梦官网 2018-05-02《皮卡丘诞生秘话》杉森建受访照片", post="2018-05-02-interview-pokemon-official-pikachu-tanjou-hiwa"),
    dict(name="田尻智", year=1996, box=(443, 34, 137, 137), src=_IA + "1996-07-01-interview-game-hihyou-1996-tajiri-kojima-nakamura-game-design/001.webp", source="ゲーム批評 1996年7月号 三人鼎谈肖像（右：田尻智）", post="1996-07-01-interview-game-hihyou-1996-tajiri-kojima-nakamura-game-design"),
    dict(name="田尻智", year=1996, box=(47, 37, 112, 112), src=_IA + "1996-08-01-interview-arcade-game-magazine-1996-tajiri-kushida-taikan-cabinets/000.webp", source="Arcade Game Magazine 1996年8月号 田尻智对谈肖像（左）", post="1996-08-01-interview-arcade-game-magazine-1996-tajiri-kushida-taikan-cabinets"),
    dict(name="田尻智", year=2007, box=(575, 55, 250, 250), src="https://gallery.pokeamice.com/scan-archive/continue-vol32-tajiri-shokotan/pages/p100_tajiri_shokotan_title.jpg", source="CONTINUE Vol.32（2007）P.100 田尻智×中川翔子特别对谈（左：田尻智）", post="2026-08-29-continue-vol32-scan-archive"),
    dict(name="中川翔子", year=2007, box=(1070, 340, 180, 180), src="https://gallery.pokeamice.com/scan-archive/continue-vol32-tajiri-shokotan/pages/p100_tajiri_shokotan_title.jpg", source="CONTINUE Vol.32（2007）P.100 田尻智×中川翔子特别对谈（右：中川翔子）", post="2026-08-29-continue-vol32-scan-archive"),
    dict(name="田尻智", year=2008, box=(227, 53, 459, 459), src="https://gallery.pokeamice.com/scan-archive/ndream-2008-10-tajiri-famicom-25th/pages/p036_tajiri_interview_p01.jpg", source="Nintendo DREAM 2008年10月号 P.36 FC诞生25周年田尻智专访", post="2008-08-21-scan-ndream-2008-10-tajiri-famicom-25th"),
    dict(name="中川翔子", year=2018, src=_IA + "2018-06-25-interview-funsproject-atsuko-nishida-shoko-nakagawa-character-design/img02.jpg", source="FUN'S PROJECT 2018-06-25 流行文化实验室对谈 · 中川翔子", post="2018-06-25-interview-funsproject-atsuko-nishida-shoko-nakagawa-character-design"),
    # 3) Nintendo Power 2000 六人合影（左起：一之濑刚、增田顺一、石原恒和、杉森建、森本茂树、太田健程）
    dict(name="一之濑刚", year=2000, box=(25, 15, 50, 55), src=_IA + "2000-07-01-interview-nintendopower-gold-silver-roundtable/Photo.webp", source="Nintendo Power 2000-07《金·银》六人座谈合影（左1：一之濑刚）", post="2000-07-01-interview-nintendopower-gold-silver-roundtable"),
    dict(name="石原恒和", year=2000, box=(195, 48, 45, 50), src=_IA + "2000-07-01-interview-nintendopower-gold-silver-roundtable/Photo.webp", source="Nintendo Power 2000-07《金·银》六人座谈合影（左3：石原恒和）", post="2000-07-01-interview-nintendopower-gold-silver-roundtable"),
    dict(name="太田健程", year=2000, box=(375, 52, 52, 55), src=_IA + "2000-07-01-interview-nintendopower-gold-silver-roundtable/Photo.webp", source="Nintendo Power 2000-07《金·银》六人座谈合影（左6：太田健程）", post="2000-07-01-interview-nintendopower-gold-silver-roundtable"),
    # 4) 核心开发者缺失年代与 Waves 3–6 新访谈补全
    dict(name="增田顺一", year=2009, box=(135, 75, 76, 76), src=_IA + "2009-02-23-interview-ign-2009-02-23-platinum-masuda-kawachimaru/000.jpg", source="IGN 2009-02-23《宝可梦 白金》专访（左：增田顺一）", post="2009-02-23-interview-ign-2009-02-23-platinum-masuda-kawachimaru"),
    dict(name="川内丸武史", year=2009, box=(307, 77, 74, 74), src=_IA + "2009-02-23-interview-ign-2009-02-23-platinum-masuda-kawachimaru/000.jpg", source="IGN 2009-02-23《宝可梦 白金》专访（右：川内丸武史）", post="2009-02-23-interview-ign-2009-02-23-platinum-masuda-kawachimaru"),
    dict(name="增田顺一", year=2009, box=(142, 38, 79, 79), src=_IA + "2009-03-24-interview-g4tv-platinum-masuda-kawachimaru/01_photo_1.webp", source="G4TV 2009-03-24《宝可梦 白金》专访（左：增田顺一）", post="2009-03-24-interview-g4tv-platinum-masuda-kawachimaru"),
    dict(name="岩田聪", year=2009, src=_IA + "2009-09-04-interview-iwata-asks-hgss-chapter-2-portable-toy-king/001.jpg", source="社長が訊く『ポケットモンスター ハートゴールド・ソウルシルバー』第2章（岩田聡）", post="2009-09-04-interview-iwata-asks-hgss-chapter-2-portable-toy-king"),
    dict(name="石原恒和", year=2009, src=_IA + "2009-09-04-interview-iwata-asks-hgss-chapter-2-portable-toy-king/003.jpg", source="社長が訊く『ポケットモンスター ハートゴールド・ソウルシルバー』第2章（石原恒和）", post="2009-09-04-interview-iwata-asks-hgss-chapter-2-portable-toy-king"),
    dict(name="森本茂树", year=2009, src=_IA + "2009-09-04-interview-iwata-asks-hgss-chapter-3-iwata-compression-stadium/002.jpg", source="社長が訊く『ポケットモンスター ハートゴールド・ソウルシルバー』第3章（森本茂樹）", post="2009-09-04-interview-iwata-asks-hgss-chapter-3-iwata-compression-stadium"),
    dict(name="石原恒和", year=2010, src=_IA + "2010-09-03-interview-4gamer-cedec-2010-ishihara-ichimura/011.jpg", source="4Gamer 2010-09-03 CEDEC 2010 特别讲座（石原恒和）", post="2010-09-03-interview-4gamer-cedec-2010-ishihara-ichimura"),
    dict(name="增田顺一", year=2014, src=_IA + "2014-05-13-interview-gameinformer-2014-05-13-masuda-music-master/000.jpg", source="Game Informer 2014-05-13 增田顺一音乐专访特写", post="2014-05-13-interview-gameinformer-2014-05-13-masuda-music-master"),
    dict(name="增田顺一", year=2014, src=_IA + "2014-09-18-interview-cesa-2014-09-18-xy-masuda-ohmori-speeches/000.jpg", source="日本游戏大赏 2014（CESA）《宝可梦 X·Y》获奖致辞（增田顺一）", post="2014-09-18-interview-cesa-2014-09-18-xy-masuda-ohmori-speeches"),
    dict(name="大森滋", year=2014, src=_IA + "2014-09-18-interview-cesa-2014-09-18-xy-masuda-ohmori-speeches/001.jpg", source="日本游戏大赏 2014（CESA）《宝可梦 X·Y》获奖致辞（大森滋）", post="2014-09-18-interview-cesa-2014-09-18-xy-masuda-ohmori-speeches"),
    dict(name="足立美奈子", year=2014, box=(320, 59, 48, 48), src=_IA + "2014-10-31-interview-2083-gamefreak-sound-team-red-green-to-oras/contentsTitle.webp", source="2083WEB 2014-10 GAME FREAK 音效团队专访横幅（中：足立美奈子）", post="2014-10-31-interview-2083-gamefreak-sound-team-red-green-to-oras"),
    dict(name="增田顺一", year=2014, src=_IA + "2014-11-21-interview-famitsu-2014-11-21-oras-nicofarre-countdown/000.webp", source="ファミ通.com 2014-11-21 ORAS 发售倒计时活动（増田順一氏）", post="2014-11-21-interview-famitsu-2014-11-21-oras-nicofarre-countdown"),
    dict(name="森本茂树", year=2014, box=(160, 120, 100, 110), src=_IA + "2014-11-21-interview-famitsu-2014-11-21-oras-nicofarre-countdown/006.jpg", source="ファミ通.com 2014-11-21 ORAS 发售倒计时活动（森本茂樹氏）", post="2014-11-21-interview-famitsu-2014-11-21-oras-nicofarre-countdown"),
    dict(name="汤山邦彦", year=2015, src=_IA + "2015-07-14-interview-movie18-yuyama-hoopa-model-sheets/036.webp", source="剧场版《光轮的超魔神 胡帕》2015-07-14 汤山邦彦导演专访", post="2015-07-14-interview-movie18-yuyama-hoopa-model-sheets"),
    dict(name="石原恒和", year=2015, box=(540, 125, 165, 165), src=_IA + "2015-09-10-interview-gamewatch-2015-09-10-pokemongo-press-conference/000.webp", source="GAME Watch 2015-09-10《Pokémon GO》东京发布会（石原恒和）", post="2015-09-10-interview-gamewatch-2015-09-10-pokemongo-press-conference"),
    dict(name="约翰·汉克", year=2015, box=(420, 145, 123, 123), src=_IA + "2015-09-10-interview-gamewatch-2015-09-10-pokemongo-press-conference/008.webp", source="GAME Watch 2015-09-10《Pokémon GO》东京发布会（左：约翰·汉克）", post="2015-09-10-interview-gamewatch-2015-09-10-pokemongo-press-conference"),
    dict(name="增田顺一", year=2015, src=_IA + "2015-09-10-interview-gamewatch-2015-09-10-pokemongo-press-conference/009.webp", source="GAME Watch 2015-09-10《Pokémon GO》东京发布会（增田顺一）", post="2015-09-10-interview-gamewatch-2015-09-10-pokemongo-press-conference"),
    dict(name="石原恒和", year=2016, src=_IA + "2016-02-27-interview-inside-2016-ishihara-20th/002.webp", source="INSIDE 2016-02-27 宝可梦20周年石原恒和专访", post="2016-02-27-interview-inside-2016-ishihara-20th"),
    dict(name="长畑成一郎", year=2016, src=_IA + "2016-03-07-interview-denfami-2016-mystery-dungeon-nakamura-nagahata/006.webp", source="電ファミニコゲーマー 2016-03-07 不可思议的迷宫对谈（长畑成一郎）", post="2016-03-07-interview-denfami-2016-mystery-dungeon-nakamura-nagahata"),
    dict(name="森本茂树", year=2016, src=_IA + "2016-04-18-interview-denfami-sonobe-gamefreak-morimoto/20150730_228.webp", source="電ファミニコゲーマー 2016-04-18 园部博之×GAME FREAK 对谈（森本茂树）", post="2016-04-18-interview-denfami-sonobe-gamefreak-morimoto"),
    dict(name="一之濑刚", year=2016, src=_IA + "2016-04-18-interview-denfami-sonobe-gamefreak-morimoto/20150730_007.webp", source="電ファミニコゲーマー 2016-04-18 园部博之×GAME FREAK 对谈（一之濑刚）", post="2016-04-18-interview-denfami-sonobe-gamefreak-morimoto"),
    dict(name="田谷正夫", year=2016, src=_IA + "2016-04-18-interview-denfami-sonobe-gamefreak-morimoto/20150730_057.webp", source="電ファミニコゲーマー 2016-04-18 园部博之×GAME FREAK 对谈（田谷正夫）", post="2016-04-18-interview-denfami-sonobe-gamefreak-morimoto"),
    dict(name="石原恒和", year=2016, src=_IA + "2016-05-24-interview-sankei-ishihara-smartphone-global-ai/001.jpg", source="产经新闻 2016-05-24 石原恒和专访", post="2016-05-24-interview-sankei-ishihara-smartphone-global-ai"),
    dict(name="增田顺一", year=2016, box=(89, 73, 53, 53), src=_IA + "2016-06-15-interview-gamewatch-2016-06-15-e3-sunmoon-masuda-ohmori/000.webp", source="GAME Watch 2016-06-15 E3 2016《太阳·月亮》专访（左：增田顺一）", post="2016-06-15-interview-gamewatch-2016-06-15-e3-sunmoon-masuda-ohmori"),
    dict(name="大森滋", year=2016, box=(265, 65, 65, 65), src=_IA + "2016-06-15-interview-gamewatch-2016-06-15-e3-sunmoon-masuda-ohmori/000.webp", source="GAME Watch 2016-06-15 E3 2016《太阳·月亮》专访（中：大森滋）", post="2016-06-15-interview-gamewatch-2016-06-15-e3-sunmoon-masuda-ohmori"),
    dict(name="约翰·汉克", year=2016, src=_IA + "2016-07-11-interview-businessinsider-2016-07-11-pokemongo-john-hanke/000.webp", source="Business Insider 2016-07-11 Niantic CEO 约翰·汉克专访", post="2016-07-11-interview-businessinsider-2016-07-11-pokemongo-john-hanke"),
    dict(name="宇都宫崇人", year=2016, src=_IA + "2016-09-09-interview-sankei-pokemon-go-utsunomiya-kawashima/001.jpg", source="产经新闻 2016-09-09《Pokémon GO》宇都宫崇人专访", post="2016-09-09-interview-sankei-pokemon-go-utsunomiya-kawashima"),
    dict(name="增田顺一", year=2016, box=(365, 40, 190, 190), src=_IA + "2016-11-18-interview-gamewatch-2016-11-18-sunmoon-launch-event/002.webp", source="GAME Watch 2016-11-18《太阳·月亮》发售纪念活动（增田顺一）", post="2016-11-18-interview-gamewatch-2016-11-18-sunmoon-launch-event"),
    dict(name="大森滋", year=2016, box=(217, 89, 176, 176), src=_IA + "2016-12-01-interview-lavacut-onm-spain-masuda-ohmori-sun-moon/002.webp", source="西班牙《官方任天堂杂志》2016-12《太阳·月亮》专访（左：大森滋）", post="2016-12-01-interview-lavacut-onm-spain-masuda-ohmori-sun-moon"),
    dict(name="增田顺一", year=2016, box=(913, 97, 167, 167), src=_IA + "2016-12-01-interview-lavacut-onm-spain-masuda-ohmori-sun-moon/002.webp", source="西班牙《官方任天堂杂志》2016-12《太阳·月亮》专访（右：增田顺一）", post="2016-12-01-interview-lavacut-onm-spain-masuda-ohmori-sun-moon"),
    dict(name="大森滋", year=2017, src=_IA + "2017-07-03-interview-denfami-ohmori-onoue-gamefreak-heritage/denfami_ohmori_20.webp", source="電ファミニコゲーマー 2017-07-03 新世代に訊く（大森滋）", post="2017-07-03-interview-denfami-ohmori-onoue-gamefreak-heritage"),
    dict(name="海野隆雄", year=2017, box=(665, 155, 110, 115), src=_IA + "2017-07-10-interview-cgworld-pokemon-sun-moon-3d-pipeline/cgworld_sm_pipeline_prof.webp", source="CGWORLD 2017-07《太阳·月亮》3D 制作管线专访合影（右1：海野隆雄）", post="2017-07-10-interview-cgworld-pokemon-sun-moon-3d-pipeline"),
    dict(name="大森滋", year=2017, box=(585, 110, 80, 90), src=_IA + "2017-07-10-interview-cgworld-pokemon-sun-moon-3d-pipeline/cgworld_sm_pipeline_prof.webp", source="CGWORLD 2017-07《太阳·月亮》3D 制作管线专访合影（右2：大森滋）", post="2017-07-10-interview-cgworld-pokemon-sun-moon-3d-pipeline"),
    dict(name="增田顺一", year=2017, src=_IA + "2017-08-15-interview-gi-2017-spinoffs/002.jpg", source="Game Informer 2017-08-15 增田顺一专访", post="2017-08-15-interview-gi-2017-spinoffs"),
    # 注意：famitsu-usum 帖子原文件命名反转，iwao_famitsu.jpg 实为大森滋，ohmori_famitsu.jpg 实为岩尾和昌（目视核对确认）
    dict(name="大森滋", year=2017, src=_IA + "2017-10-19-interview-famitsu-usum-ohmori-iwao-director/iwao_famitsu.webp", source="ファミ通 2017-10-19《究极之日·究极之月》专访（大森滋）", post="2017-10-19-interview-famitsu-usum-ohmori-iwao-director"),
    dict(name="岩尾和昌", year=2017, box=(240, 35, 195, 205), src=_IA + "2017-10-19-interview-famitsu-usum-ohmori-iwao-director/ohmori_famitsu.webp", source="ファミ通 2017-10-19《究极之日·究极之月》专访（岩尾和昌）", post="2017-10-19-interview-famitsu-usum-ohmori-iwao-director"),
    dict(name="大森滋", year=2017, box=(114, 144, 84, 84), src=_IA + "2017-10-19-interview-pocketmonsters-usum-iwao-ohmori/001.webp", source="宝可梦官网 2017-10-19《究极之日·究极之月》对谈（左：大森滋）", post="2017-10-19-interview-pocketmonsters-usum-iwao-ohmori"),
    dict(name="岩尾和昌", year=2017, box=(398, 149, 97, 97), src=_IA + "2017-10-19-interview-pocketmonsters-usum-iwao-ohmori/001.webp", source="宝可梦官网 2017-10-19《究极之日·究极之月》对谈（右：岩尾和昌）", post="2017-10-19-interview-pocketmonsters-usum-iwao-ohmori"),
    dict(name="大森滋", year=2018, box=(66, 78, 46, 46), src=_IA + "2018-05-12-interview-4gamer-2018-usum-fanmeeting/004.webp", source="4Gamer 2018-05-12《究极之日·究极之月》粉丝见面会（左：大森滋）", post="2018-05-12-interview-4gamer-2018-usum-fanmeeting"),
    dict(name="岩尾和昌", year=2018, box=(201, 86, 50, 50), src=_IA + "2018-05-12-interview-4gamer-2018-usum-fanmeeting/004.webp", source="4Gamer 2018-05-12《究极之日·究极之月》粉丝见面会（中：岩尾和昌）", post="2018-05-12-interview-4gamer-2018-usum-fanmeeting"),
    dict(name="增田顺一", year=2018, box=(395, 78, 52, 55), src=_IA + "2018-05-12-interview-4gamer-2018-usum-fanmeeting/004.webp", source="4Gamer 2018-05-12《究极之日·究极之月》粉丝见面会（右：增田顺一）", post="2018-05-12-interview-4gamer-2018-usum-fanmeeting"),
    dict(name="石原恒和", year=2018, box=(340, 170, 75, 80), src=_IA + "2018-05-30-interview-gamer-pokemon-press-conference-2018/017.webp", source="Gamer 2018-05-30 宝可梦新作战略发布会（左2：石原恒和）", post="2018-05-30-interview-gamer-pokemon-press-conference-2018"),
    dict(name="大森滋", year=2018, box=(525, 100, 75, 80), src=_IA + "2018-05-30-interview-gamer-pokemon-press-conference-2018/017.webp", source="Gamer 2018-05-30 宝可梦新作战略发布会（左3：大森滋）", post="2018-05-30-interview-gamer-pokemon-press-conference-2018"),
    dict(name="约翰·汉克", year=2018, src=_IA + "2018-05-30-interview-gamer-pokemon-press-conference-2018/039.webp", source="Gamer 2018-05-30 宝可梦新作战略发布会（视频致辞：约翰·汉克）", post="2018-05-30-interview-gamer-pokemon-press-conference-2018"),
    dict(name="增田顺一", year=2018, src=_IA + "2018-11-01-interview-pokemoncom-2018-letsgo-makers/003.webp", source="Pokemon.com 2018-11-01《Let's Go!》开发者访谈（增田顺一）", post="2018-11-01-interview-pokemoncom-2018-letsgo-makers"),
    dict(name="菜花健作", year=2018, src=_IA + "2018-11-01-interview-pokemoncom-2018-letsgo-makers/009.webp", source="Pokemon.com 2018-11-01《Let's Go!》开发者访谈（菜花健作）", post="2018-11-01-interview-pokemoncom-2018-letsgo-makers"),
    dict(name="石原恒和", year=2021, src=_IA + "2021-07-02-interview-denfami-2021-pokemon-wonder-preview/002.webp", source="電ファミニコゲーマー 2021-07-02《Pokémon WONDER》媒体发布会（石原恒和）", post="2021-07-02-interview-denfami-2021-pokemon-wonder-preview"),
    dict(name="本山敬一", year=2021, src=_IA + "2021-07-17-interview-famitsu-2021-pokemon-wonder/source-y_60ee7602b9338.webp", source="ファミ通.com 2021-07-17《Pokémon WONDER》主创专访（本山敬一）", post="2021-07-17-interview-famitsu-2021-pokemon-wonder"),
    dict(name="松丸亮吾", year=2021, box=(869, 287, 98, 98), src=_IA + "2021-07-02-interview-4gamer-2021-pokemon-wonder-press/005.webp", source="4Gamer 2021-07-02《Pokémon WONDER》媒体发布会（右：松丸亮吾）", post="2021-07-02-interview-4gamer-2021-pokemon-wonder-press"),
    dict(name="石原恒和", year=2023, box=(290, 187, 123, 123), src=_IA + "2023-10-19-interview-famitsu-detective-pikachu-returns-ishihara-jinnai/010.webp", source="ファミ通.com 2023-10-19《名侦探皮卡丘 闪电回归》对谈（左：石原恒和）", post="2023-10-19-interview-famitsu-detective-pikachu-returns-ishihara-jinnai"),
    dict(name="阵内弘之", year=2023, box=(867, 171, 127, 127), src=_IA + "2023-10-19-interview-famitsu-detective-pikachu-returns-ishihara-jinnai/010.webp", source="ファミ通.com 2023-10-19《名侦探皮卡丘 闪电回归》对谈（右：阵内弘之）", post="2023-10-19-interview-famitsu-detective-pikachu-returns-ishihara-jinnai"),
    dict(name="氏家淳子", year=2025, src=_IA + "2025-12-06-interview-creatures-recruit-director/002.webp", source="Creatures 2025-12 校招总监访谈（氏家淳子）", post="2025-12-06-interview-creatures-recruit-director"),
    dict(name="鹿瀬島英介", year=2026, src=_IA + "2026-11-27-interview-markezine-2026-pokepark-kanto-experience-design/002.webp", source="MarkeZine 2026-11-27《宝可乐园·关东》体验设计演讲（鹿瀬島英介）", post="2026-11-27-interview-markezine-2026-pokepark-kanto-experience-design"),
    dict(name="本山敬一", year=2026, src=_IA + "2026-11-27-interview-markezine-2026-pokepark-kanto-experience-design/003.webp", source="MarkeZine 2026-11-27《宝可乐园·关东》体验设计演讲（本山敬一）", post="2026-11-27-interview-markezine-2026-pokepark-kanto-experience-design"),
    dict(name="大野達也", year=2026, src=_IA + "2026-11-27-interview-markezine-2026-pokepark-kanto-experience-design/004.webp", source="MarkeZine 2026-11-27《宝可乐园·关东》体验设计演讲（大野達也）", post="2026-11-27-interview-markezine-2026-pokepark-kanto-experience-design"),
    dict(name="小暮菜月", year=2026, src=_IA + "2026-11-27-interview-markezine-2026-pokepark-kanto-experience-design/005.webp", source="MarkeZine 2026-11-27《宝可乐园·关东》体验设计演讲（小暮菜月）", post="2026-11-27-interview-markezine-2026-pokepark-kanto-experience-design"),
    # 5) 人物库原空白头像人员补齐（33 位已建档人物首次获得实拍访谈肖像）
    dict(name="川口孝司", year=2000, main=True, src=_IA + "2000-07-01-interview-nom-2000-07-takashi-kawaguchi/000.jpg", source="N.O.M 2000年7月号 任天堂广报室企画部部长 川口孝司", post="2000-07-01-interview-nom-2000-07-takashi-kawaguchi"),
    dict(name="入江胜义", year=2001, main=True, src=_IA + "2001-11-01-interview-nom-2001-pokemon-card-e-creatures/002.jpg", source="N.O.M 2001年11月号 宝可梦卡牌e 开发者访谈（入江胜义）", post="2001-11-01-interview-nom-2001-pokemon-card-e-creatures"),
    dict(name="吉田直树", year=2010, main=True, src=_IA + "2010-09-03-interview-4gamer-cedec-2010-ishihara-ichimura/012.jpg", source="4Gamer 2010-09-03 CEDEC 2010 特别讲座（吉田直树）", post="2010-09-03-interview-4gamer-cedec-2010-ishihara-ichimura"),
    dict(name="市村龙太郎", year=2010, main=True, src=_IA + "2010-09-03-interview-4gamer-cedec-2010-ishihara-ichimura/014.jpg", source="4Gamer 2010-09-03 CEDEC 2010 特别讲座（市村龙太郎）", post="2010-09-03-interview-4gamer-cedec-2010-ishihara-ichimura"),
    dict(name="山名学", year=2011, main=True, src=_IA + "2011-04-21-interview-iwata-asks-pokemon-typing-ds-vol2-genius-sonority-yamana/005.jpg", source="社長が訊く『バトル&ゲット！ポケモンタイピングDS』第2回（山名学）", post="2011-04-21-interview-iwata-asks-pokemon-typing-ds-vol2-genius-sonority-yamana"),
    dict(name="星野正昭", year=2015, box=(363, 25, 67, 67), src=_IA + "2015-02-16-interview-4gamer-pokken-tournament-harada-hoshino/014.jpg", source="4Gamer 2015-02-16 JAEPO 2015《宝可拳》专访（右：星野正昭）", post="2015-02-16-interview-4gamer-pokken-tournament-harada-hoshino"),
    dict(name="星野正昭", year=2016, box=(133, 56, 136, 136), src=_IA + "2016-05-12-interview-inside-pokken-tournament-developers/660612.webp", source="INSIDE 2016-05-12《宝可拳》开发团队专访（左：星野正昭）", post="2016-05-12-interview-inside-pokken-tournament-developers"),
    dict(name="星野正昭", year=2026, src=_IA + "2026-07-17-interview-dime-2026-champions-hoshino-kagawa-part1/001.jpg", source="@DIME 2026-07-17《Pokémon Champions》对谈前篇（星野正昭）", post="2026-07-17-interview-dime-2026-champions-hoshino-kagawa-part1"),
    dict(name="星野正昭", year=2026, src=_IA + "2026-07-17-interview-dime-2026-champions-hoshino-kagawa-part2/002.jpg", source="@DIME 2026-07-17《Pokémon Champions》对谈后篇（星野正昭）", post="2026-07-17-interview-dime-2026-champions-hoshino-kagawa-part2"),
    dict(name="星野正昭", year=2026, main=True, src=_IA + "2026-08-20-interview-famitsu-2026-champions-hoshino-2/004.webp", source="ファミ通.com 2026-08-20《Pokémon Champions》制作人星野正昭专访", post="2026-08-20-interview-famitsu-2026-champions-hoshino-2"),
    dict(name="须崎春树", year=2016, main=True, box=(456, 110, 109, 109), src=_IA + "2016-05-12-interview-inside-pokken-tournament-developers/660612.webp", source="INSIDE 2016-05-12《宝可拳》开发团队专访（右：须崎春树）", post="2016-05-12-interview-inside-pokken-tournament-developers"),
    dict(name="须贺健人", year=2016, main=True, box=(40, 44, 31, 31), src=_IA + "2016-09-30-interview-gnn-pokemon-go-tokyo-roundtable/0001446175.webp", source="GNN 2016-09-30《Pokémon GO》东京圆桌合影（左1：Niantic 须贺健人）", post="2016-09-30-interview-gnn-pokemon-go-tokyo-roundtable"),
    dict(name="髙草真生", year=2017, main=True, src=_IA + "2017-05-10-interview-pokemon-recruit-passion/002.webp", source="株式会社ポケモン 2017-05 员工座谈会（髙草真生）", post="2017-05-10-interview-pokemon-recruit-passion"),
    dict(name="寺田佑贵", year=2017, main=True, src=_IA + "2017-05-10-interview-pokemon-recruit-passion/004.webp", source="株式会社ポケモン 2017-05 员工座谈会（寺田佑贵）", post="2017-05-10-interview-pokemon-recruit-passion"),
    dict(name="的场昴树", year=2017, main=True, src=_IA + "2017-05-10-interview-pokemon-recruit-passion/006.webp", source="株式会社ポケモン 2017-05 员工座谈会（的场昴树）", post="2017-05-10-interview-pokemon-recruit-passion"),
    dict(name="林祐衣", year=2017, main=True, src=_IA + "2017-05-10-interview-pokemon-recruit-passion/008.webp", source="株式会社ポケモン 2017-05 员工座谈会（林祐衣）", post="2017-05-10-interview-pokemon-recruit-passion"),
    dict(name="小岛彬", year=2017, main=True, box=(90, 65, 130, 145), src=_IA + "2017-05-10-interview-pokemon-recruit-passion/009.webp", source="株式会社ポケモン 2017-05 员工座谈会（小岛彬）", post="2017-05-10-interview-pokemon-recruit-passion"),
    dict(name="齐田和生", year=2018, main=True, box=(170, 150, 75, 80), src=_IA + "2018-05-30-interview-gamer-pokemon-press-conference-2018/017.webp", source="Gamer 2018-05-30《宝可梦探险寻宝》主创合影（左1：齐田和生）", post="2018-05-30-interview-gamer-pokemon-press-conference-2018"),
    dict(name="松崎翼", year=2018, main=True, box=(725, 115, 78, 85), src=_IA + "2018-05-30-interview-gamer-pokemon-press-conference-2018/017.webp", source="Gamer 2018-05-30《宝可梦探险寻宝》主创合影（左4：松崎翼）", post="2018-05-30-interview-gamer-pokemon-press-conference-2018"),
    dict(name="有田满弘", year=2019, main=True, src=_IA + "2019-02-12-interview-jdn-arita-pokemon-card-illustrator/001.webp", source="JDN 2019-02-12 宝可梦卡牌公认插画师有田满弘专访", post="2019-02-12-interview-jdn-arita-pokemon-card-illustrator"),
    dict(name="那须基仁", year=2019, main=True, src=_IA + "2019-08-29-interview-cgworld-mewtwo-evolution-3dcg-olm/001.webp", source="CGWORLD 2019-08-29《超梦的逆袭 EVOLUTION》CGI 监修那须基仁专访", post="2019-08-29-interview-cgworld-mewtwo-evolution-3dcg-olm"),
    dict(name="津田明子", year=2021, main=True, src=_IA + "2021-07-17-interview-famitsu-2021-pokemon-wonder/015.webp", source="ファミ通.com 2021-07-17《Pokémon WONDER》企划负责人津田明子专访", post="2021-07-17-interview-famitsu-2021-pokemon-wonder"),
    dict(name="藤本海右", year=2021, main=True, src=_IA + "2021-07-17-interview-famitsu-2021-pokemon-wonder/016.webp", source="ファミ通.com 2021-07-17《Pokémon WONDER》主创专访（藤本海右）", post="2021-07-17-interview-famitsu-2021-pokemon-wonder"),
    dict(name="上乡赖臣", year=2023, main=True, region="left", src=_IA + "pokemoncenter-01/img_mainX7BrJsqY.webp", source="宝可梦中心社长专访 2023-03-01（左：代表取缔役社长上乡赖臣）", post="2023-03-01-interview-pokemon-center-president-kamigo-yamaoka"),
    dict(name="山冈梢", year=2023, main=True, region="right", src=_IA + "pokemoncenter-01/img_mainX7BrJsqY.webp", source="宝可梦中心社长专访 2023-03-01（右：执行役员山冈梢）", post="2023-03-01-interview-pokemon-center-president-kamigo-yamaoka"),
    dict(name="塚田拓実", year=2023, main=True, box=(275, 145, 110, 115), src=_IA + "2023-07-21-interview-famitsu-2023-pokemon-sleep-team/002.webp", source="ファミ通.com 2023-07-21《Pokémon Sleep》开发团队合影（后排左1：冢田拓实）", post="2023-07-21-interview-famitsu-2023-pokemon-sleep-team"),
    dict(name="中畑虎也", year=2023, box=(525, 110, 105, 110), src=_IA + "2023-07-21-interview-famitsu-2023-pokemon-sleep-team/002.webp", source="ファミ通.com 2023-07-21《Pokémon Sleep》开发团队合影（后排中：中畑虎也）", post="2023-07-21-interview-famitsu-2023-pokemon-sleep-team"),
    dict(name="中畑虎也", year=2024, main=True, src=_IA + "2024-11-20-interview-famitsu-pokemon-sleep-1st-anniversary-utsunomiya-nakahata/008.jpg", source="ファミ通.com 2024-11-20《Pokémon Sleep》一周年专访（中畑虎也）", post="2024-11-20-interview-famitsu-pokemon-sleep-1st-anniversary-utsunomiya-nakahata"),
    dict(name="宮川佳祐", year=2023, main=True, box=(765, 165, 100, 105), src=_IA + "2023-07-21-interview-famitsu-2023-pokemon-sleep-team/002.webp", source="ファミ通.com 2023-07-21《Pokémon Sleep》开发团队合影（后排右：宫川佳祐）", post="2023-07-21-interview-famitsu-2023-pokemon-sleep-team"),
    dict(name="首藤まり江", year=2023, main=True, box=(160, 395, 130, 135), src=_IA + "2023-07-21-interview-famitsu-2023-pokemon-sleep-team/002.webp", source="ファミ通.com 2023-07-21《Pokémon Sleep》开发团队合影（前排左：首藤まり江）", post="2023-07-21-interview-famitsu-2023-pokemon-sleep-team"),
    dict(name="小杉要", year=2023, main=True, box=(530, 345, 125, 130), src=_IA + "2023-07-21-interview-famitsu-2023-pokemon-sleep-team/002.webp", source="ファミ通.com 2023-07-21《Pokémon Sleep》开发团队合影（前排中：小杉要）", post="2023-07-21-interview-famitsu-2023-pokemon-sleep-team"),
    dict(name="寺田佑贵", year=2023, box=(945, 255, 135, 145), src=_IA + "2023-07-21-interview-famitsu-2023-pokemon-sleep-team/002.webp", source="ファミ通.com 2023-07-21《Pokémon Sleep》开发团队合影（前排右：寺田佑贵）", post="2023-07-21-interview-famitsu-2023-pokemon-sleep-team"),
    dict(name="Ayase", year=2023, main=True, box=(800, 189, 173, 173), src=_IA + "2023-12-22-interview-famitsu-2023-yoasobi-takeda-sv/002.webp", source="ファミ通.com 2023-12-22 YOASOBI×武田绫乃《Biri-Biri》对谈（右：Ayase）", post="2023-12-22-interview-famitsu-2023-yoasobi-takeda-sv"),
    dict(name="ikura", year=2023, main=True, src=_IA + "2023-12-22-interview-famitsu-2023-yoasobi-takeda-sv/005.webp", source="ファミ通.com 2023-12-22 YOASOBI×武田绫乃《Biri-Biri》对谈（ikura）", post="2023-12-22-interview-famitsu-2023-yoasobi-takeda-sv"),
    dict(name="武田绫乃", year=2023, main=True, src=_IA + "2023-12-22-interview-famitsu-2023-yoasobi-takeda-sv/006.webp", source="ファミ通.com 2023-12-22 YOASOBI×武田绫乃《Biri-Biri》对谈（武田绫乃）", post="2023-12-22-interview-famitsu-2023-yoasobi-takeda-sv"),
    dict(name="山本真史", year=2025, main=True, box=(196, 326, 68, 68), src=_IA + "2025-08-04-interview-gamemakers-cedec-2025-ptcg-pocket-cards/001.webp", source="Game Makers 2025-08-04 CEDEC 2025《PTCG Pocket》演讲（左1：山本真史）", post="2025-08-04-interview-gamemakers-cedec-2025-ptcg-pocket-cards"),
    dict(name="广田隆哉", year=2025, main=True, box=(466, 294, 72, 72), src=_IA + "2025-08-04-interview-gamemakers-cedec-2025-ptcg-pocket-cards/001.webp", source="Game Makers 2025-08-04 CEDEC 2025《PTCG Pocket》演讲（左2：广田隆哉）", post="2025-08-04-interview-gamemakers-cedec-2025-ptcg-pocket-cards"),
    dict(name="半田佑马", year=2025, main=True, box=(737, 337, 65, 65), src=_IA + "2025-08-04-interview-gamemakers-cedec-2025-ptcg-pocket-cards/001.webp", source="Game Makers 2025-08-04 CEDEC 2025《PTCG Pocket》演讲（左3：半田佑马）", post="2025-08-04-interview-gamemakers-cedec-2025-ptcg-pocket-cards"),
    dict(name="长屋悟", year=2025, main=True, box=(984, 333, 69, 69), src=_IA + "2025-08-04-interview-gamemakers-cedec-2025-ptcg-pocket-cards/001.webp", source="Game Makers 2025-08-04 CEDEC 2025《PTCG Pocket》演讲（左4：长屋悟）", post="2025-08-04-interview-gamemakers-cedec-2025-ptcg-pocket-cards"),
    # 6) 新入库受访者建档并裁切肖像（17 位）
    dict(name="中村光一", year=1996, box=(24, 57, 116, 116), src=_IA + "1996-07-01-interview-game-hihyou-1996-tajiri-kojima-nakamura-game-design/001.webp", source="ゲーム批評 1996年7月号 三人鼎谈肖像（左：中村光一）", post="1996-07-01-interview-game-hihyou-1996-tajiri-kojima-nakamura-game-design"),
    dict(name="中村光一", year=2016, main=True, src=_IA + "2016-03-07-interview-denfami-2016-mystery-dungeon-nakamura-nagahata/005.webp", source="電ファミニコゲーマー 2016-03-07 不可思议的迷宫对谈（中村光一）", post="2016-03-07-interview-denfami-2016-mystery-dungeon-nakamura-nagahata"),
    dict(name="小岛秀夫", year=1996, main=True, box=(239, 50, 132, 132), src=_IA + "1996-07-01-interview-game-hihyou-1996-tajiri-kojima-nakamura-game-design/001.webp", source="ゲーム批評 1996年7月号 三人鼎谈肖像（中：小岛秀夫）", post="1996-07-01-interview-game-hihyou-1996-tajiri-kojima-nakamura-game-design"),
    dict(name="串田理子", year=1996, main=True, box=(399, 63, 69, 69), src=_IA + "1996-08-01-interview-arcade-game-magazine-1996-tajiri-kushida-taikan-cabinets/000.webp", source="Arcade Game Magazine 1996年8月号 对谈肖像（右：串田理子）", post="1996-08-01-interview-arcade-game-magazine-1996-tajiri-kushida-taikan-cabinets"),
    dict(name="清水朋子", year=2000, main=True, src=_IA + "2000-06-01-interview-nom-2000-06-media-factory-ptcg/000.jpg", source="N.O.M 2000年6月号 Media Factory 宝可梦卡牌事业部 清水朋子", post="2000-06-01-interview-nom-2000-06-media-factory-ptcg"),
    dict(name="土屋润一郎", year=2000, main=True, src=_IA + "2000-06-01-interview-nom-2000-06-shogakukan-production-licensing/000.jpg", source="N.O.M 2000年6月号 小学馆 Production 土屋润一郎", post="2000-06-01-interview-nom-2000-06-shogakukan-production-licensing"),
    dict(name="斋藤清美", year=2000, main=True, src=_IA + "2000-06-01-interview-nom-2000-06-shogakukan-production-licensing/001.jpg", source="N.O.M 2000年6月号 小学馆 Production 斋藤清美", post="2000-06-01-interview-nom-2000-06-shogakukan-production-licensing"),
    dict(name="伏见明音", year=2000, main=True, src=_IA + "2000-06-01-interview-nom-2000-06-shogakukan-production-licensing/002.jpg", source="N.O.M 2000年6月号 小学馆 Production 伏见あかね", post="2000-06-01-interview-nom-2000-06-shogakukan-production-licensing"),
    dict(name="长田牧子", year=2000, main=True, src=_IA + "2000-07-01-interview-nom-2000-07-pokemon-center-pr/001.jpg", source="N.O.M 2000年7月号 宝可梦中心株式会社 长田牧子", post="2000-07-01-interview-nom-2000-07-pokemon-center-pr"),
    dict(name="村井由美子", year=2000, main=True, src=_IA + "2000-07-01-interview-nom-2000-07-pokemon-center-pr/002.jpg", source="N.O.M 2000年7月号 宝可梦中心株式会社 村井由美子", post="2000-07-01-interview-nom-2000-07-pokemon-center-pr"),
    dict(name="Dimitrios Chamouratidis", year=2003, main=True, box=(108, 48, 45, 50), src=_IA + "2003-12-24-interview-genius-sonority-2003-12-programmer/000.jpg", source="Genius Sonority 官网 2003-12 员工专访（Dimitrios Chamouratidis）", post="2003-12-24-interview-genius-sonority-2003-12-programmer"),
    dict(name="保谷千佳", year=2003, main=True, src=_IA + "2003-12-30-interview-genius-sonority-2003-12-graphic/000.jpg", source="Genius Sonority 官网 2003-12 员工专访（保谷千佳）", post="2003-12-30-interview-genius-sonority-2003-12-graphic"),
    dict(name="青海亮太", year=2003, main=True, box=(102, 52, 42, 46), src=_IA + "2003-12-30-interview-genius-sonority-2003-12-planning/000.jpg", source="Genius Sonority 官网 2003-12 员工专访（青海亮太）", post="2003-12-30-interview-genius-sonority-2003-12-planning"),
    dict(name="横山志织", year=2003, main=True, src=_IA + "2003-12-30-interview-genius-sonority-2003-12-secretary/000.jpg", source="Genius Sonority 官网 2003-12 员工专访（横山志织）", post="2003-12-30-interview-genius-sonority-2003-12-secretary"),
    dict(name="齐藤正刚", year=2004, main=True, box=(96, 52, 38, 42), src=_IA + "2004-02-25-interview-genius-sonority-2004-02-masataka-saito/000.jpg", source="Genius Sonority 官网 2004-02 员工专访（齐藤正刚）", post="2004-02-25-interview-genius-sonority-2004-02-masataka-saito"),
    dict(name="原田胜弘", year=2015, main=True, box=(99, 49, 66, 66), src=_IA + "2015-02-16-interview-4gamer-pokken-tournament-harada-hoshino/014.jpg", source="4Gamer 2015-02-16 JAEPO 2015《宝可拳》专访（左：原田胜弘）", post="2015-02-16-interview-4gamer-pokken-tournament-harada-hoshino"),
    dict(name="相场大佑", year=2021, main=True, src=_IA + "2021-05-11-corporate-topic-05-pokemon-fossil-museum-paleontology/001.webp", source="宝可梦企业专栏 2021-05-11《宝可梦化石博物馆》相场大佑", post="2021-05-11-corporate-topic-05-pokemon-fossil-museum-paleontology"),
    dict(name="香川爱生", year=2026, main=True, src=_IA + "2026-07-17-interview-dime-2026-champions-hoshino-kagawa-part1/002.webp", source="@DIME 2026-07-17《Pokémon Champions》对谈前篇（香川爱生）", post="2026-07-17-interview-dime-2026-champions-hoshino-kagawa-part1"),
    dict(name="香川爱生", year=2026, src=_IA + "2026-07-17-interview-dime-2026-champions-hoshino-kagawa-part2/004.webp", source="@DIME 2026-07-17《Pokémon Champions》对谈后篇（香川爱生）", post="2026-07-17-interview-dime-2026-champions-hoshino-kagawa-part2"),
    # 2026-12-16: people who had no picture. Identity comes from the caption, the printed name or the
    # alt text of the page, never from the face. Initials shared by several people carry main=False and
    # no year, so the picture shows only on the entry it was taken for.
    dict(name="T.O.", year=2013, main=True, box=(50, 66, 51, 51), src=_IA + "2013-gamefreak-recruit-3d-graphics/profile.webp", source="GAME FREAK 採用 2013「3Dグラフィック」T.O.（照片旁印有缩写）", post="2013-11-01-interview-gamefreak-recruit-3d-graphics-to-fk"),
    dict(name="F.K.", main=False, box=(405, 65, 50, 50), src=_IA + "2013-gamefreak-recruit-3d-graphics/profile.webp", source="GAME FREAK 採用 2013「3Dグラフィック」F.K.（动作组组长；照片旁印有缩写）", post="2013-11-01-interview-gamefreak-recruit-3d-graphics-to-fk"),
    dict(name="T.T.", main=False, box=(43, 68, 54, 54), src=_IA + "2013-gamefreak-recruit-programmer/profile.webp", source="GAME FREAK 採用 2013「プログラマ」T.T.（照片旁印有缩写）", post="2013-11-01-interview-gamefreak-recruit-programmer-tt-mi"),
    dict(name="M.I.", main=False, box=(410, 68, 56, 56), src=_IA + "2013-gamefreak-recruit-programmer/profile.webp", source="GAME FREAK 採用 2013「プログラマ」M.I.（图形渲染程序员；照片旁印有缩写）", post="2013-11-01-interview-gamefreak-recruit-programmer-tt-mi"),
    dict(name="T.M.", main=False, box=(80, 29, 114, 114), src=_IA + "2015-gamefreak-gear-tembo/photo_03.webp", source="GAME FREAK ギアプロジェクト 2015《TEMBO》T.M.（3D 设计师）", post="2015-08-01-interview-gamefreak-gear-tembo-turner"),
    dict(name="R.M.", main=False, box=(62, 53, 71, 71), src=_IA + "2015-gamefreak-recruit-planners/photo_03.webp", source="GAME FREAK 採用 2015「プランナー」R.M.", post="2015-10-01-interview-gamefreak-recruit-planners"),
    dict(name="H.T.（2015策划访谈）", year=2015, main=True, box=(80, 50, 75, 75), src=_IA + "2015-gamefreak-recruit-planners/photo_02.webp", source="GAME FREAK 採用 2015「プランナー」H.T.", post="2015-10-01-interview-gamefreak-recruit-planners"),
    dict(name="Y.I.", main=False, box=(70, 49, 87, 87), src=_IA + "2015-gamefreak-recruit-programmers/photo_03.webp", source="GAME FREAK 採用 2015「プログラマ」Y.I.（场地内容程序员）", post="2015-10-01-interview-gamefreak-recruit-programmers"),
    dict(name="M.K.", year=2015, main=True, box=(74, 45, 79, 79), src=_IA + "2015-gamefreak-recruit-programmers/photo_02.webp", source="GAME FREAK 採用 2015「プログラマ」M.K.", post="2015-10-01-interview-gamefreak-recruit-programmers"),
    dict(name="M.O.", main=False, box=(44, 32, 54, 54), src=_IA + "2017-gamefreak-gear-gigawrecker/profile_01.webp", source="GAME FREAK ギアプロジェクト 2017《GIGA WRECKER》M.O.", post="2017-03-01-interview-gamefreak-gear-gigawrecker"),
    dict(name="H.I.", main=False, box=(40, 35, 54, 54), src=_IA + "2017-gamefreak-gear-gigawrecker/profile_02.webp", source="GAME FREAK ギアプロジェクト 2017《GIGA WRECKER》H.I.（策划）", post="2017-03-01-interview-gamefreak-gear-gigawrecker"),
    dict(name="K.K.", main=False, box=(67, 75, 81, 81), src=_IA + "2017-gamefreak-rnd-ta/photo_03.webp", source="GAME FREAK 採用 2017「研究開発部」K.K.（技术美术）", post="2017-06-01-interview-gamefreak-rnd-ta-taya-kk"),
    dict(name="A.I.", year=2017, main=True, box=(59, 90, 97, 97), src=_IA + "2017-gamefreak-recruit-cross-industry/keyvisual.webp", source="GAME FREAK 採用 2017「異業種からの転職」A.I.（左）", post="2017-09-01-interview-gamefreak-recruit-cross-industry"),
    dict(name="S.A.", year=2017, main=True, box=(485, 75, 95, 95), src=_IA + "2017-gamefreak-recruit-cross-industry/keyvisual.webp", source="GAME FREAK 採用 2017「異業種からの転職」S.A.（中）", post="2017-09-01-interview-gamefreak-recruit-cross-industry"),
    dict(name="H.I.", main=False, box=(65, 78, 61, 61), src=_IA + "2017-gamefreak-recruit-cross-industry/photo_01.webp", source="GAME FREAK 採用 2017「異業種からの転職」H.I.（角色建模师）", post="2017-09-01-interview-gamefreak-recruit-cross-industry"),
    dict(name="Y.I.", main=False, box=(554, 61, 110, 110), src=_IA + "2019-gamefreak-recruit-pg-yi/mv.webp", source="GAME FREAK 採用 2019「プログラマ Y.I.」", post="2019-04-01-interview-gamefreak-recruit-pg-yi"),
    dict(name="M.Y.", year=2019, main=True, box=(599, 59, 104, 104), src=_IA + "2019-gamefreak-recruit-pl-my/mv.webp", source="GAME FREAK 採用 2019「プランナー M.Y.」", post="2019-04-01-interview-gamefreak-recruit-pl-my"),
    dict(name="T.T.", main=False, box=(155, 49, 109, 109), src=_IA + "gamefreak-crosstalk-programmer-2019/img-02-01.webp", source="GAME FREAK 採用 Crosstalk「プログラマ対談」2019 T.T.", post="2019-12-11-interview-gamefreak-crosstalk-programmer-2019"),
    dict(name="K.I.", main=False, box=(294, 47, 116, 116), src=_IA + "gamefreak-crosstalk-programmer-2019/img-02-02.webp", source="GAME FREAK 採用 Crosstalk「プログラマ対談」2019 K.I.（游戏程序员）", post="2019-12-11-interview-gamefreak-crosstalk-programmer-2019"),
    dict(name="A.T.", year=2024, main=True, box=(182, 133, 158, 158), src=_IA + "2021-gamefreak-crosstalk-new-graduate/member-at.webp", source="GAME FREAK 採用 Crosstalk「新卒入社 座談会」2024 member-at", post="2021-12-27-interview-gamefreak-crosstalk-new-graduate"),
    dict(name="I.F.", year=2024, main=True, box=(197, 128, 160, 160), src=_IA + "2021-gamefreak-crosstalk-new-graduate/member-if.webp", source="GAME FREAK 採用 Crosstalk「新卒入社 座談会」2024 member-if", post="2021-12-27-interview-gamefreak-crosstalk-new-graduate"),
    dict(name="K.K.", main=False, box=(196, 137, 161, 161), src=_IA + "2021-gamefreak-crosstalk-new-graduate/member-kk.webp", source="GAME FREAK 採用 Crosstalk「新卒入社 座談会」2024 member-kk", post="2021-12-27-interview-gamefreak-crosstalk-new-graduate"),
    dict(name="R.N.", year=2024, main=True, box=(176, 124, 192, 192), src=_IA + "2021-gamefreak-crosstalk-new-graduate/member-rn.jpg", source="GAME FREAK 採用 Crosstalk「新卒入社 座談会」2024 member-rn", post="2021-12-27-interview-gamefreak-crosstalk-new-graduate"),
    dict(name="R.S.", year=2024, main=True, box=(204, 148, 128, 128), src=_IA + "2021-gamefreak-crosstalk-new-graduate/member-rs.webp", source="GAME FREAK 採用 Crosstalk「新卒入社 座談会」2024 member-rs", post="2021-12-27-interview-gamefreak-crosstalk-new-graduate"),
    dict(name="T.M.", main=False, box=(184, 122, 178, 178), src=_IA + "2021-gamefreak-crosstalk-new-graduate/member-tm.webp", source="GAME FREAK 採用 Crosstalk「新卒入社 座談会」2024 member-tm", post="2021-12-27-interview-gamefreak-crosstalk-new-graduate"),
    dict(name="H.T.（系统程序员对谈）", year=2024, main=True, box=(230, 79, 151, 151), src=_IA + "2021-gamefreak-crosstalk-system-programmer/member-ht.webp", source="GAME FREAK 採用 Crosstalk「システムプログラマ対談」2024 member-ht", post="2021-12-27-interview-gamefreak-crosstalk-system-programmer"),
    dict(name="K.M.", main=False, box=(205, 80, 150, 150), src=_IA + "2021-gamefreak-crosstalk-system-programmer/member-km.webp", source="GAME FREAK 採用 Crosstalk「システムプログラマ対談」2024 member-km", post="2021-12-27-interview-gamefreak-crosstalk-system-programmer"),
    dict(name="K.I.", main=False, box=(201, 96, 171, 171), src=_IA + "2021-gamefreak-crosstalk-game-programmer/member-ki.webp", source="GAME FREAK 採用 Crosstalk「ゲームプログラマ対談」2024 member-ki", post="2021-12-27-interview-gamefreak-crosstalk-game-programmer"),
    dict(name="M.O.", main=False, box=(199, 86, 159, 159), src=_IA + "2021-gamefreak-crosstalk-game-programmer/member-mo.webp", source="GAME FREAK 採用 Crosstalk「ゲームプログラマ対談」2024 member-mo", post="2021-12-27-interview-gamefreak-crosstalk-game-programmer"),
    dict(name="M.O.", main=False, box=(218, 79, 160, 160), src=_IA + "2021-gamefreak-crosstalk-programmer/member-mo.webp", source="GAME FREAK 採用 Crosstalk「プログラマ対談」2024 member-mo", post="2021-12-27-interview-gamefreak-crosstalk-programmer"),
    dict(name="T.T.", main=False, box=(196, 84, 164, 164), src=_IA + "2021-gamefreak-crosstalk-programmer/member-tt.webp", source="GAME FREAK 採用 Crosstalk「プログラマ対談」2024 member-tt", post="2021-12-27-interview-gamefreak-crosstalk-programmer"),
    dict(name="K.F.", year=2021, main=False, box=(73, 41, 101, 101), src=_IA + "2021-gamefreak-crosstalk-planner/member-kf.jpg", source="GAME FREAK 採用 Crosstalk「プランナー対談」2021 member-kf", post="2021-12-27-interview-gamefreak-crosstalk-planner"),
    dict(name="谷博行", year=2021, main=True, box=(88, 46, 84, 84), src=_IA + "2021-gamefreak-crosstalk-planner/member-ht.jpg", source="GAME FREAK 採用 Crosstalk「プランナー対談」2021 member-ht", post="2021-12-27-interview-gamefreak-crosstalk-planner"),
    dict(name="T.K.（程序员）", year=2021, main=True, box=(93, 48, 103, 103), src=_IA + "gamefreak-crosstalk-new-programmer/member-tk.jpg", source="GAME FREAK 採用 Crosstalk「新卒プログラマ対談」2021 member-tk", post="2021-12-27-interview-gamefreak-crosstalk-new-programmer"),
    dict(name="M.I.", main=False, box=(460, 55, 107, 107), src=_IA + "gamefreak-recruit-mi/mv.webp", source="GAME FREAK 採用 社員インタビュー M.I.", post="2021-12-27-interview-gamefreak-recruit-designer-mi"),
    # 2026-12-18: this F.K. (new graduate of 2016, concept art and character design) is 橘高文美恵 - the initials, the
    # year and the job agree with the art-book interview, and the site owner confirmed it. The 2013 F.K. above is someone else.
    dict(name="橘高文美恵", year=2019, main=True, box=(176, 50, 127, 127), src=_IA + "gamefreak-recruit-fk/img-01.jpg", source="GAME FREAK 採用 社員インタビュー F.K.（2016 年应届入职的设计师；官方只署缩写，缩写、入职年份与职务均与橘高文美恵相符）", post="2021-12-27-interview-gamefreak-recruit-concept-artist-fk"),
    dict(name="R.M.", main=False, box=(349, 73, 99, 99), src=_IA + "gamefreak-recruit-rm/mv.webp", source="GAME FREAK 採用 社員インタビュー R.M.", post="2021-12-27-interview-gamefreak-recruit-planner-rm"),
    dict(name="K.F.", year=2019, main=True, box=(282, 104, 92, 92), src=_IA + "gamefreak-recruit-kf/mv.webp", source="GAME FREAK 採用 社員インタビュー K.F.", post="2021-12-27-interview-gamefreak-recruit-planner-kf"),
    dict(name="E.K.", year=2019, main=True, box=(320, 77, 113, 113), src=_IA + "gamefreak-recruit-ek/mv.webp", source="GAME FREAK 採用 社員インタビュー E.K.", post="2021-12-27-interview-gamefreak-recruit-designer-ek"),
    dict(name="K.N.", year=2019, main=True, box=(586, 60, 97, 97), src=_IA + "gamefreak-recruit-kn/mv.webp", source="GAME FREAK 採用 社員インタビュー K.N.", post="2021-12-27-interview-gamefreak-recruit-designer-kn"),
    dict(name="K.O.", year=2019, main=True, box=(283, 79, 85, 85), src=_IA + "gamefreak-recruit-ko/mv.webp", source="GAME FREAK 採用 社員インタビュー K.O.", post="2021-12-27-interview-gamefreak-recruit-programmer-ko"),
    dict(name="H.T.（2019设计师特写）", year=2019, main=True, box=(577, 58, 93, 93), src=_IA + "gamefreak-recruit-ht/mv.webp", source="GAME FREAK 採用 社員インタビュー H.T.", post="2021-12-27-interview-gamefreak-recruit-designer-ht"),
    dict(name="H.T.（2020程序员特写）", year=2020, main=True, box=(470, 57, 122, 122), src=_IA + "gamefreak-recruit-ht-pg/mv.webp", source="GAME FREAK 採用 社員インタビュー H.T.", post="2021-12-27-interview-gamefreak-recruit-programmer-ht"),
    dict(name="T.K.（程序员）", year=2025, main=True, box=(418, 82, 105, 105), src=_IA + "gamefreak-recruit-tk/mv.jpg", source="GAME FREAK 採用 社員インタビュー T.K.", post="2021-12-27-interview-gamefreak-recruit-programmer-tk"),
    dict(name="K.M.", main=False, box=(235, 99, 87, 87), src=_IA + "gamefreak-recruit-km/img-01.webp", source="GAME FREAK 採用 社員インタビュー K.M.", post="2021-12-27-interview-gamefreak-recruit-programmer-km"),
    dict(name="D.N.", year=2019, main=True, box=(180, 57, 134, 134), src=_IA + "gamefreak-recruit-dn/img-01.webp", source="GAME FREAK 採用 社員インタビュー D.N.", post="2019-12-11-interview-gamefreak-recruit-programmer-dn"),
    dict(name="诸月纱保子", year=2012, main=True, box=(62, 22, 45, 45), src=_IA + "2012-05-01-tpc-employee-morotsuki/main.jpg", source="株式会社ポケモン 採用サイト 2012 社員紹介（諸月）", post="2012-05-01-interview-tpc-employee-morotsuki"),
    dict(name="大日向俊", year=2012, main=True, box=(61, 16, 46, 46), src=_IA + "2012-05-01-tpc-employee-oohinata/main.jpg", source="株式会社ポケモン 採用サイト 2012 社員紹介（大日向）", post="2012-05-01-interview-tpc-employee-oohinata"),
    dict(name="富田裕介", year=2018, main=True, box=(345, 97, 140, 140), src=_IA + "2018-09-12-interview-businesslawyers-pokemon-legal/businesslawyers_legal_02.jpg", source="BUSINESS LAWYERS 2018-09-12 株式会社ポケモン法務 富田裕介", post="2018-09-12-interview-businesslawyers-pokemon-legal"),
    dict(name="须藤秀希", year=2019, main=True, box=(510, 290, 300, 300), src=_IA + "2019-08-29-interview-cgworld-mewtwo-evolution-3dcg-olm/002.webp", source="CGWORLD 2019-08-29 OLM Digital 须藤秀希", post="2019-08-29-interview-cgworld-mewtwo-evolution-3dcg-olm"),
    dict(name="植松俊介", year=2017, main=True, box=(133, 162, 97, 97), src=_IA + "2017-07-10-interview-cgworld-pokemon-sun-moon-3d-pipeline/cgworld_sm_pipeline_prof.webp", source="CGWORLD 2017-07-10《太阳·月亮》3D 管线 合影（图注自右起，最左：植松俊介）", post="2017-07-10-interview-cgworld-pokemon-sun-moon-3d-pipeline"),
    dict(name="高桥伸也", year=2018, main=True, box=(454, 120, 177, 177), src=_IA + "2018-05-30-interview-gamer-pokemon-press-conference-2018/10_shinya_takahashi_pokeball_plus.jpg", source="Gamer 2018-05-30 Pokémon 新作发表会 高桥伸也（任天堂）", post="2018-05-30-interview-gamer-pokemon-press-conference-2018"),
    dict(name="今村啓太", year=2021, main=True, box=(447, 125, 228, 228), src=_IA + "2021-11-29-newspicks/4718021.webp", source="NewsPicks 2021-11-29 今村啓太（株式会社ポケモン）", post="2021-11-29-interview-newspicks-pokemon-job-rotation"),
    dict(name="伊藤博人", year=2019, main=True, box=(115, 50, 75, 75), src="https://web.archive.org/web/2019im_/https://www.gamefreak.co.jp/assets/recruit/img/projectstory/gw/member-02.jpg", source="GAME FREAK 採用 Project Story《GIGA WRECKER》官方成员照（Wayback Machine）", post="2019-12-11-interview-gamefreak-projectstory-giga-wrecker"),
    dict(name="小川一美", year=2019, main=True, box=(113, 47, 76, 76), src="https://web.archive.org/web/2019im_/https://www.gamefreak.co.jp/assets/recruit/img/projectstory/gw/member-03.jpg", source="GAME FREAK 採用 Project Story《GIGA WRECKER》官方成员照（Wayback Machine）", post="2019-12-11-interview-gamefreak-projectstory-giga-wrecker"),
    dict(name="町田", year=2024, main=True, box=(695, 186, 205, 205), src="https://recruit.pokemon.co.jp/saiyo/interview/img/designer/machida-prof.jpg", source="株式会社ポケモン 採用サイト デザイナー座談会 町田", post="2024-02-15-interview-pokemon-recruit-designer"),
    dict(name="李", year=2024, main=True, box=(651, 120, 243, 243), src="https://recruit.pokemon.co.jp/saiyo/interview/img/designer/ri-prof.jpg", source="株式会社ポケモン 採用サイト デザイナー座談会 李", post="2024-02-15-interview-pokemon-recruit-designer"),
    dict(name="川島", year=2024, main=True, box=(617, 127, 244, 244), src="https://recruit.pokemon.co.jp/saiyo/interview/img/designer/kawashima-prof.jpg", source="株式会社ポケモン 採用サイト デザイナー座談会 川島", post="2024-02-15-interview-pokemon-recruit-designer"),
    dict(name="永山", year=2024, main=True, box=(682, 117, 234, 234), src="https://recruit.pokemon.co.jp/saiyo/interview/img/designer/nagayama-prof.jpg", source="株式会社ポケモン 採用サイト デザイナー座談会 永山", post="2024-02-15-interview-pokemon-recruit-designer"),
    dict(name="為藤", year=2024, main=True, box=(694, 153, 201, 201), src="https://recruit.pokemon.co.jp/saiyo/interview/img/designer/tameto-prof.jpg", source="株式会社ポケモン 採用サイト デザイナー座談会 為藤", post="2024-02-15-interview-pokemon-recruit-designer"),
    dict(name="长岛敦", year=2021, main=True, box=(1488, 845, 975, 975), src="https://www.pokemon-card.com/ex/25th/assets/images/interview/topic0-img-1.jpg", source="ポケモンカードゲーム 25周年特设站 访谈 长岛敦", post="2021-11-05-interview-pokemon-card-25th-nagashima"),
    dict(name="齐藤光辉", year=2022, main=True, box=(140, 48, 100, 100), src="https://www.ptcgic-cr.com/2024/wp-content/uploads/2022/04/sixth_01-1.jpg", source="PTCG イラストレーションコンテスト 专栏第 6 回 齐藤光辉", post="2022-04-19-interview-ptcgic-2022-col06-saito-koki-komiya-tomokazu"),
    dict(name="小宫智和", year=2022, main=True, box=(142, 44, 106, 106), src="https://www.ptcgic-cr.com/2024/wp-content/uploads/2022/04/sixth_02.jpg", source="PTCG イラストレーションコンテスト 专栏第 6 回 小宫智和", post="2022-04-19-interview-ptcgic-2022-col06-saito-koki-komiya-tomokazu"),
    dict(name="伊泽景胜", year=2016, main=True, box=(143, 48, 126, 126), src="https://web.archive.org/web/20210122101723im_/https://recruit.pokemon.co.jp/saiyo/staff/img/staff1_bg.jpg", source="株式会社ポケモン 採用サイト 2016 社員紹介 伊泽景胜（Wayback Machine）", post="2016-01-10-interview-pokemon-recruit-staff-izawa"),
    dict(name="吉原有香", year=2016, main=True, box=(101, 35, 146, 146), src="https://web.archive.org/web/20210122101723im_/https://recruit.pokemon.co.jp/saiyo/staff/img/staff2_bg.jpg", source="株式会社ポケモン 採用サイト 2016 社員紹介 吉原有香（Wayback Machine）", post="2016-01-10-interview-pokemon-recruit-staff-yoshihara"),
    dict(name="早川裕崇", year=2016, main=True, box=(122, 45, 156, 156), src="https://web.archive.org/web/20210122101723im_/https://recruit.pokemon.co.jp/saiyo/staff/img/staff5_bg.jpg", source="株式会社ポケモン 採用サイト 2016 社員紹介 早川裕崇（Wayback Machine）", post="2016-01-10-interview-pokemon-recruit-staff-hayakawa"),
    dict(name="大山功一", year=2016, main=True, box=(417, 127, 72, 72), src="https://dengekionline.com/elem/000/001/264/1264111/pokemoncomaster_01_cs1w1_720x480.jpg", source="電撃オンライン 2016-04-29《Pokémon Comaster》访谈合影（图注自左起，第三位：大山功一）", post="2016-04-29-source-dengeki-pokemon-comaster-ai"),
    dict(name="裕木奈江", year=1997, main=True, box=(252, 273, 188, 188), src="https://archive.org/download/famimaga-64-issue-28-january-1998-600dpi-ozidual/page/n69_w1600.jpg", source="ファミマガ64 1998年1月号 田尻智×裕木奈江 对谈（Internet Archive）", post="1997-11-30-scan-famimaga64-1998-01-tajiri-yuuki-interview"),
    dict(name="齐藤优史", year=2012, main=True, box=(222, 2176, 244, 244), src="https://archive.org/download/weeklyfamitsu1233_2012080209_b2w2interview/page/n1_w1600.jpg", source="週刊ファミ通 1233号（2012-08）《黑2·白2》访谈 齐藤优史（Internet Archive）", post="2012-07-19-scan-famitsu-1233-b2w2-interview"),
    dict(name="近藤孝直", year=2004, main=True, box=(1916, 1692, 140, 140), src="https://archive.org/download/nindori108_20040321_frlginterview/page/n2_w1600.jpg", source="ニンテンドードリーム 108号（2004-03-21）《火红·叶绿》开发者访谈 近藤孝直（Internet Archive）", post="2004-03-21-scan-ndream-108-frlg-developer-interview"),
    dict(name="鸟居廉功", year=2010, main=True, box=(603, 137, 156, 156), src="https://gallery.pokeamice.com/scan-archive/ndream-2010-04-creatures-ranger-interview/pages/p070_creatures_interview_p1.jpg", source="ニンテンドードリーム 2010年4月号 Creatures《宝可梦巡护员 光之轨迹》访谈 鸟居廉功", post="2010-02-20-scan-ndream-2010-04-creatures-ranger-interview"),
    dict(name="五十岚宽", year=2010, main=True, box=(934, 204, 157, 157), src="https://gallery.pokeamice.com/scan-archive/ndream-2010-04-creatures-ranger-interview/pages/p070_creatures_interview_p1.jpg", source="ニンテンドードリーム 2010年4月号 Creatures《宝可梦巡护员 光之轨迹》访谈 五十岚宽", post="2010-02-20-scan-ndream-2010-04-creatures-ranger-interview"),
    dict(name="渔康智", year=2010, main=True, box=(1264, 330, 144, 144), src="https://gallery.pokeamice.com/scan-archive/ndream-2010-04-creatures-ranger-interview/pages/p070_creatures_interview_p1.jpg", source="ニンテンドードリーム 2010年4月号 Creatures《宝可梦巡护员 光之轨迹》访谈 渔康智", post="2010-02-20-scan-ndream-2010-04-creatures-ranger-interview"),
    dict(name="饭冢雅弓", year=1998, main=True, box=(1910, 1363, 90, 90), src="https://iiif.archive.org/image/iiif/3/PokemonM01Pamphlet%2fRaw%20images%2fPage%2014.jpg/pct:0,52,100,48/2400,/0/default.jpg", source="剧场版《超梦的逆袭》场刊 1998 声优介绍 饭冢雅弓（Internet Archive）", post="1998-07-18-scan-toho-m01-pamphlet-mewtwo-strikes-back"),
    dict(name="石冢运升", year=1998, main=True, box=(1791, 1350, 90, 90), src="https://iiif.archive.org/image/iiif/3/PokemonM01Pamphlet%2fRaw%20images%2fPage%2015.jpg/pct:0,52,100,48/2400,/0/default.jpg", source="剧场版《超梦的逆袭》场刊 1998 声优介绍 石冢运升（Internet Archive）", post="1998-07-18-scan-toho-m01-pamphlet-mewtwo-strikes-back"),
    dict(name="糸井重里", year=2016, main=True, src="commons:File:Shigesato Itoi 2016 (cropped rotated).png"),
    dict(name="落合阳一", year=2022, main=True, box=(92, 69, 94, 94), src="commons:File:Yoichi Ochiai 20221002 (cropped).jpg"),
    dict(name="小田部羊一", year=2019, main=True, src="commons:File:Yoichi Kotabe.jpg"),
    dict(name="中谷芙二子", year=2022, main=True, src="commons:File:Fujiko Nakaya.jpg"),
    dict(name="佐佐木涉", year=2024, main=True, box=(458, 104, 174, 174), src="https://realsound.jp/wp-content/uploads/2024/12/20241212-sasaki-01.jpg", source="Real Sound 2024-12-23 佐佐木涉 专访"),
    dict(name="藤原ヒロシ", year=2024, main=True, box=(282, 42, 446, 446), src="https://realsound.jp/wp-content/uploads/2024/03/20240315-fujiwarahiroshi-99.jpg", source="Real Sound 2024-03 藤原ヒロシ 专访"),
    dict(name="前川贵行", main=True, box=(84, 35, 90, 90), src="https://personal.canon.jp/-/media/Project/Canon/CanonJP/Personal/product/photo-collection/photographers-e-collection/08-the-aura/image/about/who.jpg", source="キヤノン Photo Gallery「The Aura」作者介绍 前川貴行"),
    dict(name="齋藤精一", year=2022, main=True, box=(380, 180, 177, 177), src="https://media.loom-app.com/bi/dist/images/2022/02/15/ST__4063.JPG?w=1200", source="ライフハッカー・ジャパン 2022-02-28 齋藤精一 专访"),
    dict(name="乌龟松本", year=2021, main=True, box=(884, 855, 471, 471), src="https://lp.p.pia.jp/shared/materials/d2c1cba6-4a21-4c6e-a502-3fa7d33215bd/origin.jpg", source="ぴあ音楽 2021-08-11 ウルフルズ 专访 トータス松本（Vo/Gt）"),
    dict(name="铃木庆一", year=2014, main=True, box=(344, 187, 125, 125), src="https://imgcp.aacdn.jp/img-a/800/auto/aa/gm/article/4/4/9/5/6/8/800__cs1.jpg", source="All About 2014-12-02 Controversial Spark 合影（图注自左起，第三位：鈴木慶一）"),
    dict(name="斋藤直葵", year=2025, main=True, box=(589, 156, 219, 219), src="https://bunshun.ismcdn.jp/mwimgs/0/8/1500wm/img_08570983604c79e1c0b34d5eed02f51c171139.jpg", source="文春オンライン 2025-06-21 フジワラヨシト×さいとうなおき 对谈（摄影：铃木七绘）", referer="https://bunshun.jp/"),
    dict(name="Chris Brown", year=2026, main=True, box=(598, 479, 146, 146), src="https://pgw.udn.com.tw/gw/photo.php?u=https://uc.udn.com.tw/photo/t3/2026/08/30/35276881.jpg&M=1&s=Y&x=0&y=0&sw=1280&sh=853&exp=3600", source="聯合新聞網 2026-08-30 Pokémon XP 旧金山 Chris Brown（记者黄筱晴摄）"),
    dict(name="松尾谦二郎", main=True, box=(479, 98, 131, 131), src="https://images.ctfassets.net/3dzkj99ngmi9/6N66w8oFXmRPDVS6mMlNgm/9442b34411cfffe87eeffaaf8e3c6702/20240624-kenjiro-matsuo.jpg?w=1200", source="invisible designs lab. 官网成员页 松尾谦二郎"),
    dict(name="高木公知", main=True, box=(526, 103, 139, 139), src="https://images.ctfassets.net/3dzkj99ngmi9/5vcE18IIThcffxRNxXvLM8/4239a0677e0d25e4943835dd13e6f413/kiminori_takaki.jpg?w=1200", source="invisible designs lab. 官网成员页 高木公知"),
    dict(name="米田望", main=True, box=(498, 84, 138, 138), src="https://images.ctfassets.net/3dzkj99ngmi9/2nSOrc3wWS74ZHBeANyj2E/c65b0572c4939a171ce56d29d9e71c50/nozomu_yoneda.jpg?w=1200", source="invisible designs lab. 官网成员页 米田望"),
    dict(name="畠山洋一郎", main=True, box=(600, 200, 135, 135), src="https://images.ctfassets.net/3dzkj99ngmi9/30aoPvZKrPErqnsXNZn8v0/34c0df95257b0543ea805c31658560d0/20240624-DSC_1487-Edit-2_small.jpg?w=1200", source="invisible designs lab. 官网成员页 畠山洋一郎"),
    # 2026-12-20: 作曲家肖像补齐（13 位已建人物页作曲家，来源均经身份与视觉双核验）
    dict(name="橘田拓人", year=2009, main=True, box=(60, 20, 125, 125), src="bulba:File:Takuto Kitsuta.png", source="《心金·魂银》Super Music Collection 附册（经 Bulbagarden Archives）"),
    dict(name="前馬宏充", main=True, src="bulba:File:Hiromitsu Maeba.png", source="Bulbagarden Archives（File:Hiromitsu Maeba.png）"),
    dict(name="青木森一", year=1999, main=False, box=(165, 960, 108, 108), src="https://gallery.pokeamice.com/scan-archive/gs-guidebook-1999-staff-zukan-journal/pages/p199_staff_zukan_part2.jpg", source="《金·银 任天堂官方攻略本》1999 制作人员图鉴 FILE No.014 青木森一", post="1999-12-01-scan-gs-guidebook-1999-staff-zukan-journal"),
    dict(name="青木森一", main=True, src="bulba:File:Morikazu Aoki.png", source="Bulbagarden Archives（File:Morikazu Aoki.png）"),
    dict(name="黑田英明", main=True, box=(368, 52, 95, 95), src="https://www.hideakikuroda.net/wp/wp-content/themes/hk_wp32/img/about_photo.png", source="黑田英明官网（hideakikuroda.net）个人照片"),
    dict(name="Toby Fox", year=2016, main=True, src="commons:File:Toby Fox 2016 1 (cropped).png"),
    dict(name="Toby Fox", year=2017, main=False, src="commons:File:Toby Fox 2017 (cropped 3).jpg"),
    dict(name="大賀智章", main=True, src="bulba:File:Tomoaki Oga.png", source="Bulbagarden Archives（File:Tomoaki Oga.png）"),
    dict(name="谷口輝雄", year=2021, main=True, src="https://www.vgmpf.com/Wiki/images/d/da/Teruo_Taniguchi_-_01.jpg", source="SuperSweep 谷口輝雄肖像（经 VGMPF / K-ble Jungle 2021 访谈）"),
    dict(name="Yuri Habuka", year=2024, main=True, src="https://www.current-tokyo.net/wp-content/uploads/2024/09/yuri_habuka.jpg", source="カレント（Current Inc.）官网 羽深由理官方档案照"),
    dict(name="Rei Murayama", year=2022, main=True, box=(165, 15, 160, 160), src="bulba:File:Rei Murayama.png", source="GAME FREAK 採用 社員インタビュー（2022，经 Bulbagarden Archives）"),
    dict(name="佐宗綾子", year=2021, main=True, src="https://www.kblejungle.com/wp-content/uploads/2021/06/Ayako-Saso-SuperSweep-Giappone-thegem-blog-default.jpg", source="K-ble Jungle 2021-06 SuperSweep 专访 佐宗綾子"),
    dict(name="Carlos Eiene", year=2025, main=True, src="bulba:File:Carlos Eiene 2025.jpg", source="Carlos Eiene（insaneintherainmusic）2025 自拍公告照（经 Bulbagarden Archives）"),
    dict(name="細江慎治", main=True, src="https://www.vgmpf.com/Wiki/images/1/15/Shinji_Hosoe_-_1.jpg", source="細江慎治 工作室肖像（经 VGMPF）"),
    dict(name="江口孝宏", year=2021, main=True, box=(220, 75, 275, 275), src="https://www.kblejungle.com/wp-content/uploads/2021/06/Takahiro-Eguchi-Super-Sweep.jpg", source="K-ble Jungle 2021-06 SuperSweep 专访 江口孝宏"),
]


def _fetch(src, referer=None):
    """Bytes of a picture: a repo path, a URL, commons:File:… or bulba:File:… - plus a credit
    string for the Commons ones (author · licence). referer is the page the picture sits on, for the
    few hosts that serve it only with one."""
    import json
    import subprocess
    import urllib.parse
    import urllib.request
    hdr = {"User-Agent": "pokeamice-docs/1.0 (docs.pokeamice.com; portrait lookup)"}
    if referer:
        hdr["Referer"] = referer
    credit = ""
    if src.startswith("commons:") or src.startswith("bulba:"):
        api = "https://commons.wikimedia.org/w/api.php" if src.startswith("commons:") else "https://archives.bulbagarden.net/w/api.php"
        title = src.split(":", 1)[1]
        u = api + "?" + urllib.parse.urlencode({"format": "json", "action": "query", "titles": title, "prop": "imageinfo", "iiprop": "url|extmetadata", "iiurlwidth": "1000"})
        d = json.load(urllib.request.urlopen(urllib.request.Request(u, headers=hdr), timeout=60))
        page = next(iter(d["query"]["pages"].values()))
        if "imageinfo" not in page:
            raise RuntimeError(f"no such file: {title}")
        ii = page["imageinfo"][0]
        em = ii.get("extmetadata") or {}
        if src.startswith("commons:"):
            licence = em.get("LicenseShortName", {}).get("value", "")
            artist = re.sub(r"<[^>]+>", "", em.get("Artist", {}).get("value", "")).strip()
            credit = f"Wikimedia Commons {title} · {artist} · {licence}"
        src = ii.get("thumburl") or ii["url"]
    if not src.startswith("http"):
        return (ROOT / src).read_bytes(), credit
    try:
        raw = urllib.request.urlopen(urllib.request.Request(src, headers=hdr), timeout=120).read()
        if raw[:1] != b"<":
            return raw, credit
    except Exception:
        pass
    # Fandom sits behind Cloudflare, which turns urllib away; curl gets through
    import time
    for attempt in range(4):
        raw = subprocess.run(["curl", "-sL", "-A", "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36", src], capture_output=True, timeout=120).stdout
        if raw and raw[:1] != b"<":
            return raw, credit
        time.sleep(3 + 3 * attempt)
    raise RuntimeError(f"could not fetch {src}")


REGIONS = {"left": (0, 0.5), "right": (0.5, 1), "center": (0.25, 0.75), "left3": (0, 0.34), "mid3": (0.33, 0.67), "right3": (0.66, 1)}


def square_crop(raw, box=None, region=None):
    """A 240x240 portrait: around the given face box, else the largest detected face (inside `region`
    - "left" / "right" / "center" / thirds - when the photo has several people), else the middle."""
    import cv2
    import numpy as np
    from PIL import Image
    # webp and the odd format cv2 does not open: go through PIL
    img = cv2.imdecode(np.frombuffer(raw, np.uint8), cv2.IMREAD_COLOR)
    if img is None:
        pim = Image.open(io.BytesIO(raw)).convert("RGB")
        img = cv2.cvtColor(np.array(pim), cv2.COLOR_RGB2BGR)
    H, W = img.shape[:2]
    if box is None:
        casc = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
        faces = casc.detectMultiScale(cv2.cvtColor(img, cv2.COLOR_BGR2GRAY), 1.08, 5, minSize=(max(24, W // 14), max(24, H // 14)))
        faces = [tuple(int(v) for v in b) for b in faces]
        if region in REGIONS:
            lo, hi = REGIONS[region]
            faces = [b for b in faces if lo * W <= b[0] + b[2] / 2 <= hi * W]
        if faces:
            box = max(faces, key=lambda b: b[2] * b[3])
        elif region in REGIONS:  # no face found in that part: frame the part itself
            lo, hi = REGIONS[region]
            side = int((hi - lo) * W)
            box = (int(lo * W), max(0, H // 2 - side // 2), side, min(H, side))
            box = (box[0], box[1], box[2] // 2, box[3] // 2)
    if box:
        x, y, w, h = box
        side = int(max(w, h) * 1.8)
        cx, cy = x + w // 2, y + h // 2 + int(h * 0.05)
    else:
        side = min(W, H)
        cx, cy = W // 2, min(H // 2, side // 2 + H // 6)
    side = min(side, W, H)
    x0 = max(0, cx - side // 2); y0 = max(0, cy - side // 2)
    x1 = min(W, x0 + side); y1 = min(H, y0 + side); x0 = max(0, x1 - side); y0 = max(0, y1 - side)
    crop = cv2.resize(img[y0:y1, x0:x1], (240, 240), interpolation=cv2.INTER_AREA if side >= 240 else cv2.INTER_CUBIC)
    ok, buf = cv2.imencode(".jpg", crop, [cv2.IMWRITE_JPEG_QUALITY, 86])
    return buf.tobytes(), box is not None


def _post_year(stem):
    """The year an entry is dated to: its front matter, not the file name (that can be the day it was filed)."""
    f = ROOT / "_posts" / f"{stem}.md"
    m = re.search(r"^date: *['\"]?(\d{4})", f.read_text(encoding="utf-8"), re.M) if stem and f.exists() else None
    return int(m.group(1)) if m else 9999


def cmd_harvest(only=None, force=False):
    entries = load_registry()
    known = {e["name"]: e for e in entries}
    AVATARS.mkdir(parents=True, exist_ok=True)
    n_new = n_main = 0
    for row in PORTRAITS:
        name = row["name"]
        if only and name not in only:
            continue
        e = known.get(name)
        if not e:
            print(f"  ?? {name} is not in the registry"); continue
        e.setdefault("slug", slug_for(name))
        # the file's own name tags an undated picture: Takao_Unno-0.jpg -> takao-unno-0
        m = re.search(r"([^/:]+?)[.](?:jpe?g|png|webp|gif)", row["src"].lower())
        tag = str(row.get("year") or re.sub(r"[^a-z0-9]+", "-", m.group(1) if m else row["src"]).strip("-")[:32])
        fname = f"{e['slug']}-{tag}.jpg"
        web = f"/assets/img/people/{fname}"
        have = [p for p in (e.get("portraits") or []) if p.get("image") == web]
        if have and row.get("post") and have[0].get("post") != row["post"]:
            # a second picture from the same year, bound to another entry: its own file, tagged by that entry
            import hashlib
            tag = f"{tag}-{hashlib.md5(row['post'].encode()).hexdigest()[:4]}"
            fname = f"{e['slug']}-{tag}.jpg"
            web = f"/assets/img/people/{fname}"
            have = [p for p in (e.get("portraits") or []) if p.get("image") == web]
        if have and (AVATARS / fname).exists() and not force:
            continue
        try:
            raw, credit = _fetch(row["src"], row.get("referer"))
            jpg, by_face = square_crop(raw, row.get("box"), row.get("region"))
        except Exception as ex:
            print(f"  !! {name}: {ex}"); continue
        (AVATARS / fname).write_bytes(jpg)
        source = row.get("source") or credit
        if credit and row.get("source"):
            source = f"{row['source']} · {credit}"
        entry = {"image": web}
        if row.get("year"):
            entry["year"] = row["year"]
        entry["source"] = source
        if row.get("post"):
            entry["post"] = row["post"]
        if not have:
            e.setdefault("portraits", []).append(entry)
            n_new += 1
        else:
            have[0].update(entry)
        if row.get("main") or (row.get("main") is None and not e.get("avatar")):  # main=False: never the avatar
            (AVATARS / (e["slug"] + ".jpg")).write_bytes(jpg)
            e["avatar"] = f"/assets/img/people/{e['slug']}.jpg"
            e["avatar_source"] = source
            n_main += 1
        print(f"  {name:8s} {tag:>6s} {'face' if by_face else 'mid '} <- {row['src'][-60:]}")
    for e in entries:
        if e.get("portraits"):
            e["portraits"].sort(key=lambda p: (p.get("year") or _post_year(p.get("post")), p["image"]))
    save_registry(entries)
    print(f"harvest: {n_new} portraits added, {n_main} main portraits set; {sum(1 for e in entries if e.get('avatar'))} people with a portrait")


# ---------------------------------------------------------------- pages
def cmd_pages():
    entries = load_registry()
    PAGES.mkdir(parents=True, exist_ok=True)
    for old in PAGES.glob("*.md"):
        old.unlink()
    n = 0
    for e in entries:
        if e.get("kind") in ("character", "figure"):
            continue
        fm = {"layout": "person-disambiguation" if e.get("kind") == "disambiguation" else "person", "title": e["name"], "person": e["name"], "slug": e["slug"], "permalink": f"/people/{e['slug']}/",
              "aliases": e.get("aliases") or [], "avatar": e.get("avatar") or "", "avatar_source": e.get("avatar_source") or "",
              "search": False, "sitemap": True}
        text = "---\n" + yaml.safe_dump(fm, allow_unicode=True, sort_keys=False, width=1000) + "---\n"
        (PAGES / f"{e['slug']}.md").write_text(text, encoding="utf-8", newline="\n")
        n += 1
    index = {"layout": "people-index", "title": "人物", "permalink": "/people/", "search": False}
    (PAGES / "index.md").write_text("---\n" + yaml.safe_dump(index, allow_unicode=True, sort_keys=False) + "---\n", encoding="utf-8", newline="\n")
    print(f"pages: {n} person pages + index")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["registry", "harvest", "portraits", "commons", "pages", "all"])
    ap.add_argument("--only", nargs="*", help="harvest: just these names")
    ap.add_argument("--force", action="store_true", help="harvest: redo portraits that are already there")
    a = ap.parse_args()
    if a.cmd in ("registry", "all"):
        cmd_registry()
    if a.cmd in ("harvest", "all"):
        cmd_harvest(only=a.only, force=a.force)
    if a.cmd == "portraits":
        cmd_portraits()
    if a.cmd == "commons":
        cmd_commons()
    if a.cmd in ("pages", "all"):
        cmd_pages()


if __name__ == "__main__":
    main()

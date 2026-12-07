"""收录 2021 年《Pokémon WONDER》发布会与先行体验三篇日文媒体报道（PKMN-1613..1615），
保留原文排版结构（署名、分隔线、段内换行、并排对比图组、嵌入 YouTube 视频、双语图注）
与字体强调细节（正文加粗及電ファミ语义色块强调），并同步两篇配套来源登记。

用法：
    python -X utf8 tools/import_pokemon_wonder_1208.py
"""
from __future__ import annotations

import csv
import json
import re
import statistics
import sys
from pathlib import Path

import yaml
from bs4 import BeautifulSoup, NavigableString, Tag

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parent.parent
CACHE_WEB = ROOT / "data" / "cache_web"

RELATED_WONDER = [
    "/访谈翻译/翻译/访谈整理/interview-famitsu-2021-pokemon-wonder/",
    "/官方档案/专题报道/corporate-topic-07-pokemon-wonder-nature-forest-adventure/",
    "/访谈资料/来源登记/source-coton-2021-hamano-pokemon-wonder-soundtope/",
    "/访谈翻译/翻译/媒体专访/interview-inside-2026-pokepark-kanto-ohno-tatsuya/",
    "/访谈翻译/翻译/访谈整理/interview-markezine-2026-pokepark-kanto-experience-design/",
]

COLOR_MAP = {
    "#0e7e12": "green",
    "#020c7d": "navy",
    "#fc6621": "orange",
}


def _color_tone(tag: Tag) -> str | None:
    st = (tag.get("style") or "").lower()
    for hex_c, tone in COLOR_MAP.items():
        if hex_c in st:
            return tone
    return None


def render_inline_md(el: Tag) -> tuple[str, list[str]]:
    """Convert a Denfami <p> element to verbatim Markdown preserving **bold**,
    <br/> visual breaks (as double newlines for audit_reading_integrity safety),
    and ordered semantic color tones for each <strong> span."""
    tones: list[str] = []

    def walk(node, in_strong: bool = False, cur_tone: str | None = None) -> str:
        if isinstance(node, NavigableString):
            return str(node)
        if not isinstance(node, Tag):
            return ""
        if node.name == "br":
            return "\n\n"
        tone = _color_tone(node) or cur_tone
        if node.name in ("strong", "b"):
            inner = "".join(walk(c, True, tone) for c in node.children).strip()
            if not inner:
                return ""
            # Check if a child <span> carries the color tone
            if tone is None:
                for sp in node.find_all("span"):
                    t2 = _color_tone(sp)
                    if t2:
                        tone = t2
                        break
            tones.append(tone or "plain")
            return f"**{inner}**"
        return "".join(walk(c, in_strong, tone) for c in node.children)

    raw = walk(el)
    # Clean per-paragraph leading full-width indent and internal whitespace while preserving \n\n
    parts = [re.sub(r"[ \t]+", " ", p).strip().lstrip("\u3000") for p in raw.split("\n\n")]
    text = "\n\n".join(p for p in parts if p)
    return text, tones


def build_denfami_items() -> list[dict]:
    html = (CACHE_WEB / "denfami-2021-pokemon-wonder-preview.html").read_text(encoding="utf-8", errors="replace")
    soup = BeautifulSoup(html, "lxml")
    body = soup.select_one("#articleBody")
    assert body is not None

    slug = "2021-07-02-interview-denfami-2021-pokemon-wonder-preview"
    img_base = f"/assets/img/interviews/{slug}"

    # Paragraph/heading translations aligned 1:1 with Denfami DOM order (excluding byline)
    zh_paras = [
        # 0: Lead
        "株式会社宝可梦将于 7 月 17 日在读卖乐园内开放自然冒险项目**《Pokémon WONDER（宝可梦WONDER）》**。开幕前夕，7 月 1 日举办了面向媒体的发布会与先行体验会。本文主要聚焦先行体验会的现场情况进行报道。",
        # 1: p[05] (with \n\n and green)
        "《Pokémon WONDER》可谓只有被大自然环抱的读卖乐园才能实现的企划。园内有一片**约 20 年间完全未被利用、面积约 4500 平方米的森林**。\n\n这里呈现出一派纯粹的大自然风貌，而最大限度地利用这片林地、不借助任何数字设备在现实中寻找宝可梦，正是本活动的魅力所在。",
        # 2: p[06] (with \n\n and 3x navy)
        "初代**《宝可梦 红·绿》**发售至今已过去 25 年。在町田市出生长大的田尻智，童年时曾在森林般的自然环境中沉迷昆虫采集，由这段经历诞生的正是**《宝可梦》**。\n\n宝可梦公司社长**石原恒和**表示，《Pokémon WONDER》或许正是能让参加者最贴近田尻智原体验的活动。",
        # 3: p[08] (navy)
        "负责本次活动策划与演出的 SIX INC. **本山敬一**表示，《Pokémon WONDER》的目标，是让孩子们通过宝可梦亲近自然、痛痛快快地玩一场。",
        # 4: p[09]
        "如今对自然感兴趣却不敢迈出一步的孩子越来越多，如何让他们主动投身自然，是本次活动最大的课题。团队最看重的是把宝可梦藏在何处、如何隐藏，千方百计设计出能促使孩子走进自然的机关。",
        # 5: p[11] (navy)
        "知名解谜创作者、RIDDLER 社长**松丸亮吾**此前参与过多项宝可梦相关活动。不过以往设计的解谜虽有动脑与顿悟的畅快感，终究存在“出题者”向玩家抛题的结构。",
        # 6: p[12]
        "因此，他向石原恒和提出“想做出更高层次、让玩家享受自主思考乐趣的体验”，这一想法便成了本次企划的起点。",
        # 7: p[14] (with \n\n and navy)
        "对于提供场地的读卖乐园而言，这次合作也是一次重新发掘自身魅力的契机。读卖乐园的**曾原俊雄**介绍，自己从业数十年间几乎从未用于活动的区域此次被选中。\n\n借由《宝可梦》这一强大内容得到活化，也发掘出了读卖乐园自身的潜力。",
        # 8: H2
        "从浓雾演出开启非日常的冒险",
        # 9: p[17]
        "铺垫略长，下面直接介绍活动流程。实际先行体验会因安排原因调整了先后顺序，这里按正式体验的推进路线整理说明。",
        # 10: p[18] (navy)
        "体验者首先会进入名为**“研究员大厅”**的建筑。这里是行前说明的起点，会通过动画介绍整个活动的背景与概要。",
        # 11: p[21] (2x navy)
        "参加者的任务是化身宝可梦调查员，找出藏在森林里的宝可梦。路线分为**“古代石垣路线”**和**“低语竹林路线”**两条，各处共隐藏着 50 种以上的宝可梦。若想走遍全部路线，至少需要参加两次。",
        # 12: p[22]
        "本次体验以“古代石垣路线”为主展开探索。",
        # 13: p[24] (navy, green)
        "行前说明结束后，首个前往的区域是**“Wonder Field”**。其实在走过去的路上，非日常的体验便已悄然开始——**沿步道前行时，四周会突然涌出雾气**。",
        # 14: p[25] (navy)
        "这股雾浓得几乎超出“浓雾”的程度，不只眼前，连脚下都难以看清。但正是这份紧张感，仿佛一下子拨动了启程冒险的开关。据介绍，这段雾的演出由以“雾之雕塑家”闻名的**中谷芙二子**监修。",
        # 15: p[27]
        "进入“Wonder Field”探索前，参加者会领到标有“01”的小册子，里面印着区域地图，背面则是クレソ博士整理的调查笔记。大家便以此为线索，在真实林地里开始寻找宝可梦。",
        # 16: p[28] (orange)
        "最先抵达的“Wonder Field”相当于整场活动的教学区。大家先在此开展第一轮调查，在限时内尽可能多地找出宝可梦。**现场还会向参加者出借数码相机**，方便随时拍下发现的宝可梦。",
        # 17: p[29]
        "只有这一区域是“古代石垣路线”与“低语竹林路线”的共用起点，之后两条路线便会分道扬镳。结束“Wonder Field”后，会再领到“02”号册子继续探索，完成后再换“03”号册子进入下一区域。",
        # 18: H2
        "藏在意想不到之处的宝可梦们",
        # 19: p[33] (with \n\n and navy)
        "“Wonder Field”附近有一栋名为**“先人书斋”**的陈旧建筑，设定为クレソ博士的祖母初次踏入这片森林时使用的书斋。\n\n这里同样是探索区域，屋内陈设着各式物件，十分能勾起好奇心。",
        # 20: p[36] (3x navy)
        "“先人书斋”旁还有另一处探索区**“林隙空地”**，场内留有露营般的篝火残迹与帐篷。这一带可以找到**绿毛虫**和**橡实果**。",
        # 21: p[37]
        "就算事先大概知道它们长什么样，真要在自然风景中找出宝可梦也相当不易。不过随着眼睛逐渐适应，有的人或许很快就能敏锐察觉藏在各处的身影。",
        # 22: H2
        "最大限度沿用场地原有的自然环境",
        # 23: p[44]
        "虽然不在“古代石垣路线”内，我们这次也顺道体验了另一条路线的“低语竹林”。这里是一片颇适合拍照的茂密竹林，而为本次活动补种的竹子其实只有大约 3 根。",
        # 24: p[46] (green)
        "令人佩服的一点是，通往各区域的**沿途各处都装有扬声器，播放着奇妙的声响**。其中也包含鸟鸣声，据称还刻意追求让林间真鸟听到广播鸟鸣后作出回应的效果。",
        # 25: p[47] (navy)
        "最后介绍的是“古代石垣”区域。顾名思义，这里立着仿佛遗迹般的石墙，潜藏着**结草儿、铁甲蛹、木木枭**等宝可梦。",
        # 26: p[53]
        "完成全部 3 个区域的调查后，最后向クレソ博士提交报告，活动便告一段落。结束时除了探索用的册子外，还会获赠一本硬卡纸封面的纪念册。",
        # 27: H2
        "大自然独有的小插曲？",
        # 28: p[56]
        "由于全程在自然林地行走，碰上这次这样的雨天，鞋子难免沾满泥巴。部分路段还有积水与泥泞，不过这些大概也正属于真实自然体验的一部分。",
        # 29: p[57]
        "此外，就像这次体验会一样，受天气影响，个别区域也可能暂时无法开放。运营方正在研究应对方案，而这种不确定性或许也是户外自然活动独有的特征。",
        # 30: p[59] (with \n\n and green)
        "还有另一种不同于天气的自然影响。带队引导我们小组的本山敬一透露，**布置在自然中的宝可梦有时会被狸猫或蚂蚁等野生动物啃食**。\n\n这虽是坚持使用自然素材带来的结果，团队也在挑选不易引发此类状况的材料。",
        # 31: p[60] (with \n\n)
        "各探索区域之间需要走上一段路，颇有几分轻徒步的感觉。对早已习惯都市生活的孩子和大人来说，与家人伙伴一同林间寻宝，必定会成为难忘的回忆。\n\n活动虽为不定期举办，还是非常推荐趁着夏日来感受一番。",
    ]

    # Captions for PH02..PH25 (24 figures; PH01 has no caption)
    denfami_caps_zh = {
        2: "宝可梦公司社长石原恒和。",
        3: "SIX INC. 的本山敬一。",
        4: "RIDDLER 社长松丸亮吾。",
        5: "研究员大厅建筑，同时也用作发布会场地。",
        6: "研究员大厅内部似乎陈列着关于宝可梦的各种情报……！？",
        7: "クレソ博士（CV：坂本真绫）与皮卡丘（CV：大谷育江）登场，行前说明随之开始。",
        8: "亲身体验时，或许会惊讶于“雾居然这么浓！？”",
        9: "这就是“Wonder Field”。遗憾的是当天从早上下起的雨影响了场地状况，此次体验会未能入内调查。",
        10: "探索过程中发给参加者的小册子。体验会时一次发了 3 册，正式活动则会按顺序逐册发放。“古代石垣路线”为橙色封面，“低语竹林路线”为绿色封面，以此作区分。至于里面的内容，欢迎亲自参加活动一探究竟。",
        11: "先人书斋。建筑外墙缠满藤蔓，看上去颇有年代感。",
        12: "这里似乎也进行过宝可梦研究……不过目前仍在开发阶段，正式开放时可能还会有所调整。",
        13: "这就是“林隙空地”。左后方似乎延伸着一条兽道般的小径。",
        14: "孩子们找到的是藏在树叶上的绿毛虫。",
        15: "这是绿毛虫的特写。要找出它恐怕相当不易？",
        16: "试着翻动堆在一起的树果……",
        17: "橡实果就藏在这里！据说团队专门找来外形接近橡实果的北海道橡果，再装上木制小脚制作而成。",
        18: "探索区域“低语竹林”，满眼翠绿，看起来也颇具疗愈感。",
        19: "“古代石垣路线”的高潮探索区域——“古代石垣”。",
        20: "试着摇晃树木……",
        21: "结草儿从树上垂落下来！",
        22: "草木间藏着铁甲蛹的身影。它是用一整片棕榈叶编织成形，再以胡颓子叶点缀双眼制作而成的。",
        23: "在树枝间发现了木木枭！这是以樟木雕刻成型，再以山茶花叶做成领结的作品。",
        24: "活动结束时获赠的纪念册。旁边的黄色数码相机是用来拍摄所发现宝可梦的租借设备。",
        25: "在各探索区域之间移动的途中，也同样能感受到这样的自然风貌。",
    }

    items: list[dict] = []
    para_i = 0
    img_i = 0
    ratios: list[float] = []

    for el in body.children:
        if not isinstance(el, Tag):
            continue
        if el.name == "nav" or (el.name == "div" and "contentbtn-box" in (el.get("class") or [])):
            continue
        if el.name == "hr":
            items.append({"type": "hr"})
        elif el.name == "table" and "table-cap" in (el.get("class") or []):
            img_i += 1
            im = el.find("img")
            alt = im.get("alt", "《Pokémon WONDER》发布会现场主图") if im else "《Pokémon WONDER》发布会现场主图"
            items.append({
                "type": "image",
                "image": f"{img_base}/{img_i:03d}.jpg",
                "alt": alt,
            })
        elif el.name == "figure":
            img_i += 1
            cap_el = el.find("figcaption")
            cap_orig = cap_el.get_text(" ", strip=True) if cap_el else ""
            cap_zh = denfami_caps_zh[img_i]
            items.append({
                "type": "image",
                "image": f"{img_base}/{img_i:03d}.jpg",
                "alt": cap_zh,
                "caption": cap_zh,
                "caption_original": cap_orig,
            })
        elif el.name in ("h2", "h3"):
            orig = el.get_text(" ", strip=True)
            zh = zh_paras[para_i]
            para_i += 1
            items.append({
                "type": "heading",
                "level": int(el.name[1]),
                "original": orig,
                "translation": zh,
            })
        elif el.name == "p":
            txt_plain = el.get_text("", strip=True)
            if not txt_plain:
                continue
            if txt_plain.startswith("取材・文／"):
                items.append({
                    "original": txt_plain,
                    "translation": "采访・撰文／高岛おしゃむ",
                    "byline": True,
                    "align": "right",
                })
                continue
            orig_md, tones = render_inline_md(el)
            zh = zh_paras[para_i]
            para_i += 1
            # Assert bold counts match 1:1
            assert orig_md.count("**") == zh.count("**"), (
                f"Denfami bold mismatch at para {para_i-1}: orig={orig_md.count('**')} zh={zh.count('**')}\n{orig_md}\n{zh}"
            )
            row: dict = {"original": orig_md, "translation": zh}
            if tones and any(t != "plain" for t in tones):
                assert len(tones) * 2 == orig_md.count("**")
                row["em_tones"] = tones
            items.append(row)
            ratios.append(len(zh.replace("*", "")) / max(1, len(orig_md.replace("*", ""))))

    assert para_i == len(zh_paras), f"Denfami para mismatch: {para_i} vs {len(zh_paras)}"
    assert img_i == 25, f"Denfami img mismatch: {img_i} vs 25"
    print(f"denfami: {len(items)} items (25 imgs, 1 hr, 1 byline, {para_i} text/h2), median ZH/JA = {statistics.median(ratios):.3f}, max = {max(ratios):.3f}")
    return items


def build_4gamer_items() -> list[dict]:
    raw = (CACHE_WEB / "4gamer-2021-pokemon-wonder-press.html").read_bytes()
    html = raw.decode("utf-8")
    soup = BeautifulSoup(html, "lxml")
    ec = soup.select_one("div.maintxt div.entry-content")
    assert ec is not None

    slug = "2021-07-02-interview-4gamer-2021-pokemon-wonder-press"
    img_base = f"/assets/img/interviews/{slug}"

    zh_paras = [
        "宝可梦公司于 2021 年 7 月 1 日宣布，在大自然中寻找隐藏宝可梦的自然冒险活动**《Pokémon WONDER（宝可梦WONDER）》**将于 2021 年 7 月 17 日正式开放。",
        "《Pokémon WONDER》开放了读卖乐园深处此前从未对外公开的原生自然区域，让参加者在其中寻找融入自然的宝可梦。2021 年度预计举办至 2022 年 4 月 3 日，门票已于 7 月 1 日起在 Asoview! 开启预约。",
        "登台发言的宝可梦公司社长石原恒和表示，这项活动是“宝可梦中最为原初的体验”，贴近 25 年前打造初代《宝可梦 红·绿》的 GAME FREAK 田尻智的童年经历。田尻智出生长大的町田市就在读卖乐园西南约 10 公里处，在大自然中与昆虫、动物的接触正是《宝可梦》灵感的原点，而《Pokémon WONDER》最接近那份原初体验。",
        "他同时表示，《Pokémon WONDER》不含数字要素，十分狂野，可能会流汗甚至弄得手脚满是泥巴，希望大家做好心理准备前来挑战。",
        "随后，负责打造《Pokémon WONDER》的创意总监本山敬一（SIX INC.）与解谜创作者松丸亮吾（RIDDLER）登台，讲解了项目的核心看点。",
        "本山敬一介绍，团队在构思以自然与宝可梦为主题的新玩法时，将目标定为“让孩子们通过宝可梦亲近自然、尽情玩耍”。对于“对自然有兴趣却心怀犹豫”的孩子，如何促使他们主动迈入自然，是本项目最大的课题。",
        "为攻克这一难题，团队最下功夫的是“如何隐藏宝可梦”。为了让人无论如何都愿意踏进自然，宝可梦被藏在不拨开草木、不翻动泥土就找不到的地方，借此营造出如同实地寻找昆虫与生物的体验。",
        "据他回忆，试玩时曾看到连蚂蚁都不敢碰的孩子，为了找宝可梦直接钻进满是虫子的草丛，这让团队切实感受到宝可梦能够消除孩子与自然之间的隔阂。",
        "松丸亮吾此前也曾做过宝可梦卡牌与解谜结合的活动，但这次的切入点截然不同——不是由出题者向参加者发问，而是让参加者享受自己主动思考的乐趣。企划前团队实地入林观察，发现了许多野生生物留下的痕迹，遂参照这些发现，定下了“在各处留下仿佛宝可梦曾到访过的痕迹”的设计方向。",
        "发给参加者的调查笔记上并不会写“请找出这里的宝可梦”这类指令，只记录调查队过去的研究成果。参加者需自行甄别信息、展开探险来发现宝可梦。松丸亮吾指出，出于“想见宝可梦”的心情，自己动脑又动身去思考，正是这项活动的核心理念。",
        "接下来结合先行体验会的现场情况，介绍《Pokémon WONDER》的具体内容。",
        "参加者将作为“クレソ博士”调查队的一员“宝可梦调查员”，探索占地 4500 平方米的“稻城之森”。5 个区域内共藏有 50 种以上宝可梦，目标是用租借的相机拍下它们的身影。",
        "调查路线分为两条，通过首个区域“Wonder Field”后，会分岔前往“古代石垣”或“低语竹林”。单次路线可探索 3 个区域，想走完全部 5 个区域至少需要参加两次。",
        "参加者会在接受行前说明的“研究员大厅”领到对应路线的调查笔记和用于拍摄宝可梦的相机。",
        "正如本山敬一在发布会上所说，绝大多数宝可梦光靠站着看根本找不到，必须对照调查笔记亲手接触自然、追寻留下的痕迹。隐藏其中的宝可梦也以融入自然的方式呈现，如草编的铁甲蛹、橡果做的橡实果、木雕的木木枭等，找到时格外令人欣喜。",
        "活动支持最多 6 人组队报名，“Wonder Field”之后的区域均由各小组单独探索。每个区域设有停留时限，全程约 90 分钟。",
        "相机拍下的宝可梦照片仅用于结束时的调查报告，拍摄数据无法带走。此外，因涉及解谜剧透，场内个人录像与摄影目前也在考虑禁止，具体规则将于开放前公布。",
        "本次先行体验会因当天早晨一直在下雨，地面十分泥泞，鞋子和裤脚都沾满了泥巴。由于事前已有会弄脏衣物的提醒，穿了户外鞋才没出岔子；现场四周几乎全是未经修整的自然环境，弄脏或打湿在所难免，建议穿着耐脏衣物前来，夏季还需做好防蚊、防晒与防暑措施。",
        "参加年龄限小学生以上，常规票价为成人（初中生以上）4900 日元、小学生 1800 日元（均含税及读卖乐园入园费）。单人成人报名需付两人份费用（9800 日元），3 人以上适用团体优惠；每两名小学生须有一名 18 岁以上成人陪同。详情请参阅官网或 Asoview! 购票页。",
    ]

    fg_caps_zh = {
        2: "皮卡丘与《Pokémon WONDER》开发团队（左起松丸亮吾、石原恒和、本山敬一）",
        3: "向参加者委托调查任务的クレソ博士（CV：坂本真绫）与皮卡丘（CV：大谷育江）",
        4: "宝可梦公司社长石原恒和",
        5: "SIX INC. 本山敬一（左）与 RIDDLER 松丸亮吾（右）",
        6: "据悉，身为宝可梦粉丝的本山敬一的女儿在家中发现蝴蝶蛹时，虽然饶有兴致地观察却不愿将其带进屋里，这件事影响了本次项目的理念",
        7: "想要找到大量宝可梦，亲手触碰自然是必不可少的设计",
        8: "印有区域地图与宝可梦调查记录的调查笔记",
        9: "调查笔记上记录的宝可梦痕迹示例",
        10: "虽有痕迹却不见宝可梦身影，需要从这里再进一步去寻找",
        11: "拨开草丛往里看，便能发现走路草的身影。据悉，如何设计出让人主动想去寻找宝可梦的提示颇费了一番功夫",
        12: "接受行前说明的研究员大厅，也是调查的起点",
        13: "研究员大厅内挂着标示各区域的地图。上面使用的是原创文字，据说各有含义",
        14: "发给参加者的地图与相机。不同路线的地图颜色各异",
        15: "首个区域“Wonder Field”。据说仅这一片区域里就藏着相当数量的宝可梦",
        16: "关键路口设有路标，沿着它前往各自路线对应的调查区域吧",
        17: "悄然停栖在树枝上的铁甲蛹",
        18: "树荫深处露出了木木枭的身影",
        19: "另一条路线中的“低语竹林”。各区域虽有工作人员驻守，但仅负责确认与引导参加者，不会提供提示",
        20: "“先人小屋”是设定为クレソ博士祖母曾经使用过的宝可梦研究小屋",
        22: "摆有露营装备的“林隙空地”。区域内放置的物品基本上都可以触碰，上面有时也会留有宝可梦的痕迹",
        23: "刻画在树叶上的绿毛虫。也有以这种方式呈现的宝可梦",
        24: "橡果堆里藏着橡实果",
    }

    items: list[dict] = [
        {
            "original": "ライター：稲元徹也",
            "translation": "撰稿：稻元彻也",
            "byline": True,
            "align": "right",
        }
    ]
    para_i = 0
    img_i = 0
    buf: list[str] = []
    ratios: list[float] = []

    def flush_buf():
        nonlocal para_i
        if not buf:
            return
        text = re.sub(r"[ \t\r\n]+", " ", "".join(buf)).strip()
        buf.clear()
        if not text:
            return
        zh = zh_paras[para_i]
        para_i += 1
        assert text.count("**") == zh.count("**"), f"4Gamer bold mismatch at {para_i-1}"
        items.append({"original": text, "translation": zh})
        ratios.append(len(zh.replace("*", "")) / max(1, len(text.replace("*", ""))))

    for el in ec.children:
        if isinstance(el, NavigableString):
            t = str(el).replace("\r", "").replace("\n", "")
            if t.strip():
                buf.append(t)
        elif isinstance(el, Tag):
            if el.name == "br":
                flush_buf()
            elif el.name == "strong":
                inner = el.get_text(" ", strip=True)
                if inner:
                    buf.append(f"**{inner}**")
            elif el.name == "div":
                cls = el.get("class") or []
                if any(c in ("CARDVIEW_CONTAINER", "emphasis") for c in cls):
                    flush_buf()
                    continue
            elif el.name == "table":
                flush_buf()
                tbl_cap_el = el.find("caption")
                tbl_cap = tbl_cap_el.get_text(" ", strip=True) if tbl_cap_el else ""
                tds = [td for td in el.find_all("td") if td.find("img")]
                is_pair = len(tds) == 2
                for j, td in enumerate(tds):
                    img_i += 1
                    td_cap = td.get_text(" ", strip=True)
                    cap_orig = td_cap or (tbl_cap if j == 0 else "")
                    row: dict = {
                        "type": "image",
                        "image": f"{img_base}/{img_i:03d}.jpg",
                        "alt": fg_caps_zh.get(img_i, f"《Pokémon WONDER》4Gamer 现场图片 {img_i:02d}"),
                    }
                    if is_pair:
                        row["pair"] = "start" if j == 0 else "end"
                    if img_i in fg_caps_zh:
                        row["caption"] = fg_caps_zh[img_i]
                        row["caption_original"] = cap_orig
                    items.append(row)
            else:
                t = el.get_text(" ", strip=True)
                if t:
                    buf.append(t)
    flush_buf()

    assert para_i == len(zh_paras), f"4Gamer para mismatch: {para_i} vs {len(zh_paras)}"
    assert img_i == 24, f"4Gamer img mismatch: {img_i} vs 24"
    print(f"4gamer: {len(items)} items (24 imgs, 6 pairs, 1 byline, {para_i} text), median ZH/JA = {statistics.median(ratios):.3f}, max = {max(ratios):.3f}")
    return items


def build_gamewatch_items() -> list[dict]:
    html = (CACHE_WEB / "gamewatch-2021-pokemon-wonder-press.html").read_text(encoding="utf-8", errors="replace")
    soup = BeautifulSoup(html, "lxml")
    mc = soup.select_one("div.main-contents")
    assert mc is not None

    slug = "2021-07-01-interview-gamewatch-2021-pokemon-wonder-press"
    img_base = f"/assets/img/interviews/{slug}"

    zh_paras = [
        "深入 20 年未曾开发过的森林寻找宝可梦的自然冒险项目《Pokémon WONDER（宝可梦WONDER）》正式公布。",
        "如前所述，《Pokémon WONDER》大胆利用了读卖乐园深处的森林区域。活动概要此前已作报道，本文重点介绍发布会与先行体验会的现场实况。",
        "挥汗如雨、沾满泥巴的宝可梦探索",
        "发布会上，宝可梦公司社长石原恒和、负责打造的 SIX INC. 创意总监本山敬一，以及 RIDDLER 社长松丸亮吾共同登台。",
        "石原恒和介绍道：“《Pokémon WONDER》是一项完全不用数字设备来寻找宝可梦的玩法。会出汗，手脚也会沾满泥巴，让大家在拨开自然草木、亲自行走的过程中感受它的魅力。”提及《宝可梦》源自原作者田尻智少年时代热衷的捕虫经历时，他说道：“田尻先生长大的町田市就在这里西南约 10 公里处。最贴近那份原点体验的，或许就是《Pokémon WONDER》了。”",
        "随后，本山敬一与松丸亮吾分享了《Pokémon WONDER》的制作经过与设计意图。",
        "本山敬一表示，希望借由这一项目让大家体会“投身自然、刻意去触碰各种事物”的乐趣，并谈道：“现代的孩子大多不太敢碰虫子之类的东西，但借着宝可梦的力量，他们就会主动钻进草丛。我想让孩子们体会到在大自然中玩耍的喜悦。”",
        "以解谜创作者闻名的松丸亮吾在本项目中主要负责“寻找宝可梦的提示设计”。据他介绍，《Pokémon WONDER》最讲究的是重视“自主思考”，刻意不把它做成套路化的解谜。",
        "例如，其中一条线索写着：“发现紫色的痕迹断断续续地延伸。顺着痕迹追过去，却在草丛前中断了。”实地搜寻一番，便能在草丛某处找到“中途消失的紫色脚印”。",
        "这里的关键在于“从痕迹展开想象”——顺着脚印再往草丛深处拨开，就能发现走路草。通过珍视孩子“想见到宝可梦”的心情，让谜题与宝可梦一同融入自然，从而避免了“为了出题而出题”的解谜感。",
        "构思宝可梦与谜题时，有时会先根据森林环境挑选契合的宝可梦，有时也会先有谜题点子再定宝可梦。据悉，只要宝可梦没能自然融入环境，哪怕谜题构想再精彩也会被毙掉，“打造出让人不觉得是提示的引导流程”尤其费尽心思。",
        "挖土、探洞：什么都试试才是探索诀窍！",
        "发布会后的体验会上，我们实际踏入《Pokémon WONDER》区域，体验了部分探索流程。",
        "场地深入森林的程度超出想象。虽出于安全考量做了一定修整，20 年未被使用的林地风貌几乎原样保留，完全感觉不到身处读卖乐园内，一瞬间便仿佛置身真正的大自然。",
        "场内划分出多个区域，两条路线经过的区块各不相同。参加者会领到地图、充当线索的调查报告，以及拍摄宝可梦用的相机。",
        "探索的一大特色在于“基本上什么都可以摸着试试”。正如松丸亮吾在发布会上举的走路草一例，想发现宝可梦就必须亲自采取行动。",
        "痕迹终归只是提示，接下来就得自己拨开草丛、翻动泥土，或是把手伸进可疑的洞穴里探查。现场也会分发劳保手套，反倒鼓励大家“什么都动手试一试”。",
        "开阔的自然区域内还设有休憩处及不知何人留下的研究室等场所，里面的开关和箱子都可以随意触碰。为了找到宝可梦，手脚越动越起劲，等真发现它时……连大人也会忍不住脱口喊出“啊！找到了！”。",
        "宝可梦留下的痕迹有的显眼，有的则须仔细端详才能察觉。循着线索耐心观察眼前的一草一木，《Pokémon WONDER》便会展现出愈发深厚的乐趣。想痛快动脑又动身体验寻找宝可梦的人，绝对值得一试。",
    ]

    gw_caps_zh = {
        2: "宝可梦公司社长石原恒和",
        3: "SIX INC. 创意总监本山敬一",
        4: "手持结草儿讲解的本山敬一",
        5: "RIDDLER 社长松丸亮吾",
        6: "活动入口处的招牌",
        8: "皮卡丘连背面都制作精良，踮脚仰望的姿态和脚底沾泥的细节堪称一绝",
        9: "听取活动说明的“研究员大厅”",
        10: "大厅内还陈列着地图",
        11: "发给参加者的部分装备",
        12: "区域入口设有喷雾演出，以“雾之雕塑”闻名的中谷芙二子工作室参与了制作",
        13: "走入雾中后视野会一度完全白茫茫一片，图为雾气渐散时的状态，无需言语便营造出“踏入宝可梦世界”的氛围",
        14: "两条路线都会最先抵达的“Wonder Field”，四处可见引人注目的装置。因雨后地面状况不佳未能下去，但正式体验时会先在这里开始第一轮探索。画面中看到的轨道属于过山车“Bandit”",
        15: "通往竹林的小路",
        16: "名为“古代石垣”的区域。周围布置了扬声器，将实地录制的环境音与宝可梦叫声混合播放，甚至会引来林间真鸟回应扬声器里的鸟鸣，让人体会到虚构与现实界线交融的氛围",
        17: "做出特定举动后就会现身眼前的结草儿。顺带一提，宝可梦们尽可能采用自然素材制作，贴在结草儿身上的树叶便是从周边林地实际采来的",
        19: "散落着橡果的地方，仔细寻找就能发现橡实果",
        25: "每个区域都很有探索价值，看到可疑之处就大胆上手摸摸看吧",
        28: "此外还有铁甲蛹、木木枭与绿毛虫。它们藏在哪里、要怎么才能找到，就留待亲自参加活动时揭晓了",
    }

    items: list[dict] = [
        {
            "original": "安田俊亮",
            "translation": "撰文：安田俊亮",
            "byline": True,
            "align": "right",
        }
    ]
    para_i = 0
    img_i = 0
    vid_i = 0
    ratios: list[float] = []

    for sec in mc.select(":scope > div.contents-section"):
        for child in sec.children:
            if not isinstance(child, Tag):
                continue
            cls = child.get("class") or []
            if "related-links" in cls or "contents-copyright" in cls or "clear" in cls:
                continue
            if child.name in ("h2", "h3"):
                orig = child.get_text(" ", strip=True)
                zh = zh_paras[para_i]
                para_i += 1
                items.append({
                    "type": "heading",
                    "level": int(child.name[1]),
                    "original": orig,
                    "translation": zh,
                })
            elif child.name == "p":
                orig = re.sub(r"[ \t\r\n]+", " ", child.get_text()).strip().lstrip("\u3000")
                if not orig:
                    continue
                zh = zh_paras[para_i]
                para_i += 1
                items.append({"original": orig, "translation": zh})
                ratios.append(len(zh) / max(1, len(orig)))
            elif "movie" in cls:
                fr = child.find("iframe")
                if fr and fr.get("src"):
                    m = re.search(r"/embed/([A-Za-z0-9_-]+)", fr["src"])
                    if m:
                        vid_i += 1
                        vid_orig = child.get_text(" ", strip=True)
                        items.append({
                            "type": "video",
                            "youtube": m.group(1),
                            "caption": "【《Pokémon WONDER》演示：在雾中前行】",
                            "caption_original": vid_orig,
                        })
            elif "image-wrap" in cls:
                cols = child.select("div.column")
                for col in cols:
                    im = col.find("img")
                    if not im:
                        continue
                    img_i += 1
                    cap_el = col.select_one(".caption")
                    cap_orig = cap_el.get_text(" ", strip=True) if cap_el else ""
                    row: dict = {
                        "type": "image",
                        "image": f"{img_base}/{img_i:03d}.jpg",
                        "alt": gw_caps_zh.get(img_i, f"《Pokémon WONDER》GAME Watch 现场图片 {img_i:02d}"),
                    }
                    if img_i in gw_caps_zh:
                        row["caption"] = gw_caps_zh[img_i]
                        row["caption_original"] = cap_orig
                    items.append(row)

    assert para_i == len(zh_paras), f"GAME Watch para mismatch: {para_i} vs {len(zh_paras)}"
    assert img_i == 28, f"GAME Watch img mismatch: {img_i} vs 28"
    assert vid_i == 1, f"GAME Watch video mismatch: {vid_i} vs 1"
    print(f"gamewatch: {len(items)} items (28 imgs, 1 video, 1 byline, {para_i} text/h2), median ZH/JA = {statistics.median(ratios):.3f}, max = {max(ratios):.3f}")
    return items


def dump_post(path: Path, fm: dict, body: str = "") -> None:
    y = yaml.safe_dump(fm, allow_unicode=True, sort_keys=False, width=1000)
    content = f"---\n{y}---\n" + (f"\n{body.strip()}\n" if body.strip() else "")
    path.write_text(content, encoding="utf-8", newline="\n")
    print(f"WROTE {path.relative_to(ROOT)}")


def main() -> None:
    posts_specs = [
        # --- PKMN-1613: Denfami ---
        (
            "2021-07-02-interview-denfami-2021-pokemon-wonder-preview",
            {
                "layout": "interview-editorial",
                "archive_type": "interview_translation",
                "interview_id": "PKMN-1613",
                "title": "電ファミニコゲーマー 2021：《Pokémon WONDER》发布会与先行体验报告——自然素材宝可梦也会遭野生狸猫与蚂蚁啃食？",
                "display_title": "自然素材宝可梦的森林冒险：《Pokémon WONDER》先行体验",
                "dek": "2021 年 7 月 1 日读卖乐园《Pokémon WONDER》媒体发布会与先行体验会实录。石原恒和、本山敬一、松丸亮吾及读卖乐园曾原俊雄四方登台发言，并收录本山敬一领队时透露的“自然素材宝可梦遭狸猫与蚂蚁啃食”、林间扬声器引来真鸟回应、自然工艺细节及中谷芙二子浓雾演出等一线幕后。",
                "original_title": "自然素材で作られたポケモンがタヌキやアリに食べられてしまうことも!? 大自然の中でポケモンを探すアトラクション「ポケモンワンダー」にさっそく行ってみた！",
                "date": "2021-07-02",
                "era_skin": "2019",
                "categories": ["访谈翻译", "翻译", "媒体专访"],
                "tags": [
                    "访谈", "電ファミニコゲーマー", "Pokémon WONDER", "宝可梦WONDER",
                    "读卖乐园", "石原恒和", "本山敬一", "松丸亮吾", "曾原俊雄",
                    "中谷芙二子", "SIX", "RIDDLER", "线下体验", "自然体验",
                ],
                "publication": "電ファミニコゲーマー（2021-07-02）",
                "source_kind": "event_report",
                "author": "高島おしゃむ",
                "interviewer": "高島おしゃむ（電ファミニコゲーマー）",
                "interviewee": "石原恒和、本山敬一、松丸亮吾、曾原俊雄",
                "translator": "PokeAmice（对照日文原页逐段译校）",
                "original_lang": "ja",
                "translation_lang": "zh-CN",
                "source": {
                    "title": "自然素材で作られたポケモンがタヌキやアリに食べられてしまうことも!? 大自然の中でポケモンを探すアトラクション「ポケモンワンダー」にさっそく行ってみた！",
                    "url": "https://news.denfaminicogamer.jp/kikakuthetower/210702j",
                    "language": "ja",
                    "source_type": "event_report",
                },
                "original_link": "https://news.denfaminicogamer.jp/kikakuthetower/210702j",
                "summary": "2021 年 7 月 2 日電ファミニコゲーマー刊载的记者高岛おしゃむ现场报道，记录 7 月 1 日在读卖乐园举办的《Pokémon WONDER》媒体发布会与先行体验会。报道完整汇集四方发言：宝可梦公司社长石原恒和将其定位为最贴近田尻智在町田市采集昆虫原体验的活动；SIX 本山敬一说明以“藏在何处、如何隐藏”引导孩子迈入自然的思路；RIDDLER 松丸亮吾回顾自己因不满足于“出题者抛题”而向石原提议自主思考型玩法的企划缘起；读卖乐园曾原俊雄亦从场地提供方角度谈及数十年来几乎未启用的林地因宝可梦而重焕潜力。随后的“古代石垣路线”与“低语竹林”实探记录了中谷芙二子监修的浓雾演出、仅补种约 3 根竹子的原生竹林、能引来林间真鸟呼应的隐蔽扬声器、北海道橡果橡实果/棕榈叶铁甲蛹/樟木雕木木枭等手工艺细节，以及本山敬一带队时透露的“自然素材宝可梦偶被野生狸猫与蚂蚁啃食”等幕后插曲。",
                "entities": {
                    "people": ["石原恒和", "本山敬一", "松丸亮吾", "曾原俊雄", "中谷芙二子"],
                    "works": ["Pokémon WONDER"],
                },
                "relations": {"related_posts": RELATED_WONDER},
                "workflow": {
                    "fetch": "live",
                    "translation": "manual",
                    "proofreading": "manual-verified",
                    "published": "published",
                },
                "parallel_items": build_denfami_items(),
            },
            {
                "id": "PKMN-1613",
                "generation": "第八世代",
                "outlet": "電ファミニコゲーマー",
                "type": "Event Report",
                "people": ["石原恒和", "本山敬一", "松丸亮吾", "曾原俊雄", "中谷芙二子"],
            },
        ),
        # --- PKMN-1614: 4Gamer ---
        (
            "2021-07-02-interview-4gamer-2021-pokemon-wonder-press",
            {
                "layout": "interview-editorial",
                "archive_type": "interview_translation",
                "interview_id": "PKMN-1614",
                "title": "4Gamer 2021：《Pokémon WONDER》发布会与先行体验报告——在读卖乐园广阔森林中重温“宝可梦的原点”",
                "display_title": "在读卖乐园广阔森林中重温“宝可梦的原点”",
                "dek": "2021 年 7 月 2 日 4Gamer 记者稻元彻也撰写的《Pokémon WONDER》发布会与先行体验报告。石原恒和点出田尻智成长地町田市距读卖乐园仅西南约 10 公里并直言“做好流汗沾泥的觉悟”；本山敬一分享试玩时不敢碰蚂蚁的孩子冲进草丛的瞬间；松丸亮吾详解实地入林观察生物痕迹、调查笔记只录过往研究不设指令的设计逻辑。",
                "original_title": "「Pokémon Wonder」発表会＆先行体験会レポート。よみうりランドの広大な森の中で“ポケモンの原点”を体験しよう",
                "date": "2021-07-02",
                "era_skin": "2019",
                "categories": ["访谈翻译", "翻译", "媒体专访"],
                "tags": [
                    "访谈", "4Gamer", "Pokémon WONDER", "宝可梦WONDER",
                    "读卖乐园", "石原恒和", "本山敬一", "松丸亮吾",
                    "田尻智", "SIX", "RIDDLER", "线下体验", "自然体验",
                ],
                "publication": "4Gamer.net（2021-07-02）",
                "source_kind": "event_report",
                "author": "稲元徹也",
                "interviewer": "稲元徹也（4Gamer.net）",
                "interviewee": "石原恒和、本山敬一、松丸亮吾",
                "translator": "PokeAmice（对照日文原页逐段译校）",
                "original_lang": "ja",
                "translation_lang": "zh-CN",
                "source": {
                    "title": "「Pokémon Wonder」発表会＆先行体験会レポート。よみうりランドの広大な森の中で“ポケモンの原点”を体験しよう",
                    "url": "https://www.4gamer.net/games/999/G999905/20210702058/",
                    "language": "ja",
                    "source_type": "event_report",
                },
                "original_link": "https://www.4gamer.net/games/999/G999905/20210702058/",
                "summary": "2021 年 7 月 2 日 4Gamer.net 刊载的记者稻元彻也现场报道，详录 7 月 1 日《Pokémon WONDER》发布会与雨后先行体验会。石原恒和指出，田尻智出生长大的町田市就在读卖乐园西南约 10 公里处，这项不含数字要素、会流汗沾泥的户外探索是“宝可梦中最为原初的体验”。本山敬一说明团队如何借“不拨草挖土就找不到”的藏匿设计化解孩子对自然的犹豫，并提到试玩中原本怕蚂蚁的孩子主动钻进草丛寻找宝可梦。松丸亮吾则阐述团队在企划前先入林观察野生生物痕迹、确立“留下宝可梦曾到访痕迹”及调查笔记不给直接指令的设计思路。后半部分系统记录了 4500 平方米“稻城之森”两条分岔路线、90 分钟小组独占制、草编铁甲蛹/橡果橡实果/木雕木木枭等自然素材表现、禁拍防剧透规则及票价年龄规范。",
                "entities": {
                    "people": ["石原恒和", "本山敬一", "松丸亮吾"],
                    "works": ["Pokémon WONDER"],
                },
                "relations": {"related_posts": RELATED_WONDER},
                "workflow": {
                    "fetch": "live",
                    "translation": "manual",
                    "proofreading": "manual-verified",
                    "published": "published",
                },
                "parallel_items": build_4gamer_items(),
            },
            {
                "id": "PKMN-1614",
                "generation": "第八世代",
                "outlet": "4Gamer.net",
                "type": "Event Report",
                "people": ["石原恒和", "本山敬一", "松丸亮吾"],
            },
        ),
        # --- PKMN-1615: GAME Watch ---
        (
            "2021-07-01-interview-gamewatch-2021-pokemon-wonder-press",
            {
                "layout": "interview-editorial",
                "archive_type": "interview_translation",
                "interview_id": "PKMN-1615",
                "title": "GAME Watch 2021：森林各处都藏着宝可梦！《Pokémon WONDER》发布会与抢先体验报告",
                "display_title": "森林各处都藏着宝可梦！《Pokémon WONDER》抢先体验",
                "dek": "2021 年 7 月 1 日 GAME Watch 记者安田俊亮采写的《Pokémon WONDER》发布会与先行体验报告。收录石原恒和、本山敬一、松丸亮吾的多段现场直引发言，详述“紫色脚印在草丛前中断→发现走路草”的线索实例、松丸亮吾“只要宝可梦没能自然融入环境，再精彩的谜题也一律弃用”的制作原则，以及现场喷雾演示视频与 28 张实拍图录。",
                "original_title": "森のそこら中にポケモンがいる！「ポケモンワンダー」を一足さきに体験",
                "date": "2021-07-01",
                "era_skin": "2019",
                "categories": ["访谈翻译", "翻译", "媒体专访"],
                "tags": [
                    "访谈", "GAME Watch", "Pokémon WONDER", "宝可梦WONDER",
                    "读卖乐园", "石原恒和", "本山敬一", "松丸亮吾", "中谷芙二子",
                    "田尻智", "SIX", "RIDDLER", "线下体验", "自然体验",
                ],
                "publication": "GAME Watch（2021-07-01）",
                "source_kind": "event_report",
                "author": "安田俊亮",
                "interviewer": "安田俊亮（GAME Watch）",
                "interviewee": "石原恒和、本山敬一、松丸亮吾",
                "translator": "PokeAmice（对照日文原页逐段译校）",
                "original_lang": "ja",
                "translation_lang": "zh-CN",
                "source": {
                    "title": "森のそこら中にポケモンがいる！「ポケモンワンダー」を一足さきに体験",
                    "url": "https://game.watch.impress.co.jp/docs/kikaku/1335472.html",
                    "language": "ja",
                    "source_type": "event_report",
                },
                "original_link": "https://game.watch.impress.co.jp/docs/kikaku/1335472.html",
                "summary": "2021 年 7 月 1 日 GAME Watch 刊载的安田俊亮现场报道，记录《Pokémon WONDER》发布会登台发言与抢先体验实感。石原恒和直引原话强调本项目完全摒弃数字设备、让人在流汗沾泥与亲自行走中贴近田尻智在町田市捕虫的原点体验；本山敬一谈及借助宝可梦力量让怕虫的孩子主动迈入草丛；松丸亮吾以“草丛前中断的紫色脚印→走路草”为例，说明如何围绕“从痕迹展开想象”避免套路化解谜，并透露只要宝可梦无法自然融入森林，再出色的谜题构想都会被弃用，“打造不让人觉得是提示的引导流程”最耗心血。体验部分配有 28 张现场实拍与中谷芙二子浓雾演示视频，聚焦“戴着劳保手套什么都能动手试”的身体探索感。",
                "entities": {
                    "people": ["石原恒和", "本山敬一", "松丸亮吾", "中谷芙二子"],
                    "works": ["Pokémon WONDER"],
                },
                "relations": {"related_posts": RELATED_WONDER},
                "workflow": {
                    "fetch": "live",
                    "translation": "manual",
                    "proofreading": "manual-verified",
                    "published": "published",
                },
                "parallel_items": build_gamewatch_items(),
            },
            {
                "id": "PKMN-1615",
                "generation": "第八世代",
                "outlet": "GAME Watch",
                "type": "Event Report",
                "people": ["石原恒和", "本山敬一", "松丸亮吾", "中谷芙二子"],
            },
        ),
    ]

    catalog_path = ROOT / "data" / "pokemon_1000_interviews.json"
    csv_path = ROOT / "data" / "pokemon_1000_interviews.csv"
    catalog = json.loads(catalog_path.read_text(encoding="utf-8"))
    by_id = {r.get("id"): r for r in catalog}

    for slug, fm, cat_meta in posts_specs:
        post_rel = f"_posts/{slug}.md"
        dump_post(ROOT / post_rel, fm)
        entry = {
            "id": cat_meta["id"],
            "title": fm["title"],
            "original_title": fm["original_title"],
            "url": fm["original_link"],
            "source_url": fm["original_link"],
            "archive_url": fm["original_link"],
            "date": fm["date"],
            "people": cat_meta["people"],
            "interviewees": cat_meta["people"],
            "generation": cat_meta["generation"],
            "language": "JA",
            "outlet": cat_meta["outlet"],
            "type": cat_meta["type"],
            "tags": fm["tags"],
            "summary": fm["summary"],
            "post_file": post_rel,
            "imported_post_path": post_rel,
            "file_path": post_rel,
            "imported_post_slug": slug,
            "status": "imported",
            "era_skin": fm["era_skin"],
            "content_tier": "verbatim_bilingual",
        }
        if cat_meta["id"] in by_id:
            by_id[cat_meta["id"]].update(entry)
        else:
            catalog.append(entry)
            by_id[cat_meta["id"]] = entry

    catalog_path.write_text(json.dumps(catalog, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"UPDATED {catalog_path.relative_to(ROOT)} (total={len(catalog)})")

    csv_fields = [
        "id", "title", "original_title", "url", "archive_url", "date", "people",
        "generation", "language", "outlet", "type", "tags", "summary",
        "post_file", "status", "era_skin",
    ]
    with csv_path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=csv_fields)
        w.writeheader()
        for r in catalog:
            ppl = r.get("people") or []
            tags = r.get("tags") or []
            w.writerow({
                "id": r.get("id", ""),
                "title": r.get("title", ""),
                "original_title": r.get("original_title", ""),
                "url": r.get("url", r.get("source_url", "")),
                "archive_url": r.get("archive_url", ""),
                "date": r.get("date", ""),
                "people": "; ".join(ppl) if isinstance(ppl, list) else str(ppl),
                "generation": r.get("generation", ""),
                "language": r.get("language", ""),
                "outlet": r.get("outlet", ""),
                "type": r.get("type", ""),
                "tags": "; ".join(tags) if isinstance(tags, list) else str(tags),
                "summary": r.get("summary", ""),
                "post_file": r.get("post_file", ""),
                "status": r.get("status", ""),
                "era_skin": r.get("era_skin", ""),
            })
    print(f"SYNCED {csv_path.relative_to(ROOT)} ({len(catalog)} rows)")


if __name__ == "__main__":
    main()

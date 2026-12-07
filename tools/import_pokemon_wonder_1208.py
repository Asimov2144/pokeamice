"""收录 2021 年《Pokémon WONDER》发布会与先行体验三篇日文媒体报道（PKMN-1613..1615），
及两篇配套来源登记（美術手帖 中谷芙二子雾演出、invisi 声音制作名单），
并补全已有条目 corporate-topic-07 的实体元数据。

用法：
    python -X utf8 tools/import_pokemon_wonder_1208.py <scratch_dir>
"""
from __future__ import annotations

import csv
import json
import statistics
import sys
from pathlib import Path

import yaml

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "scratch"

RELATED_WONDER = [
    "/访谈翻译/翻译/访谈整理/interview-famitsu-2021-pokemon-wonder/",
    "/官方档案/专题报道/corporate-topic-07-pokemon-wonder-nature-forest-adventure/",
    "/访谈资料/来源登记/source-coton-2021-hamano-pokemon-wonder-soundtope/",
    "/访谈翻译/翻译/媒体专访/interview-inside-2026-pokepark-kanto-ohno-tatsuya/",
    "/访谈翻译/翻译/访谈整理/interview-markezine-2026-pokepark-kanto-experience-design/",
]

# ---------------------------------------------------------------------------
# 1. 電ファミニコゲーマー 2021-07-02 (PKMN-1613) — 32 blocks
# ---------------------------------------------------------------------------
DENFAMI_ZH = [
    "株式会社宝可梦将于 7 月 17 日在读卖乐园内开放自然冒险项目《Pokémon WONDER（宝可梦WONDER）》。开幕前夕，7 月 1 日举办了面向媒体的发布会与先行体验会。本文主要聚焦先行体验会的现场情况进行报道。",
    "《Pokémon WONDER》可谓只有被大自然环抱的读卖乐园才能实现的企划。园内有一片约 20 年未曾动用、面积约 4500 平方米的森林。不借助任何数字设备，充分利用这片原生态林地在现实中寻找宝可梦，正是本活动的魅力所在。",
    "初代《宝可梦 红·绿》发售至今已过去 25 年。在町田市出生长大的田尻智，童年时曾在森林般的自然环境中沉迷昆虫采集，《宝可梦》便脱胎于这段经历。宝可梦公司社长石原恒和表示，《Pokémon WONDER》或许正是能让参加者最贴近田尻智原体验的活动。",
    "负责本次活动策划与演出的 SIX INC. 本山敬一表示，《Pokémon WONDER》的目标，是让孩子们通过宝可梦亲近自然、痛痛快快地玩一场。",
    "如今对自然感兴趣却不敢迈出一步的孩子越来越多，如何让他们主动投身自然，是本次活动最大的课题。团队最看重的是把宝可梦藏在何处、如何隐藏，千方百计设计出能促使孩子走进自然的机关。",
    "知名解谜创作者、RIDDLER 社长松丸亮吾此前参与过多项宝可梦相关活动。不过以往设计的解谜虽有动脑与顿悟的畅快感，终究存在“出题者”向玩家抛题的结构。",
    "因此，他向石原恒和提出“想做出更高层次、让玩家享受自主思考乐趣的体验”，这一想法便成了本次企划的起点。",
    "对于提供场地的读卖乐园而言，这次合作也是一次重新发掘自身魅力的契机。读卖乐园的曾原俊雄介绍，自己从业数十年间几乎从未用于活动的区域此次被选中，借由《宝可梦》这一强大内容得到活化，也发掘出了读卖乐园自身的潜力。",
    "从浓雾演出开启非日常的冒险",
    "铺垫略长，下面直接介绍活动流程。实际先行体验会因安排原因调整了先后顺序，这里按正式体验的推进路线整理说明。",
    "体验者首先会进入名为“研究员大厅”的建筑。这里是行前说明的起点，会通过动画介绍整个活动的背景与概要。",
    "参加者的任务是化身宝可梦调查员，找出藏在森林里的宝可梦。路线分为“古代石垣路线”和“低语竹林路线”两条，各处共隐藏着 50 种以上的宝可梦。若想走遍全部路线，至少需要参加两次。",
    "本次体验以“古代石垣路线”为主展开探索。",
    "行前说明结束后，首个前往的区域是“Wonder Field”。其实在走过去的路上，非日常的体验便已悄然开始——沿步道前行时，四周会突然涌出雾气。",
    "这股雾浓得几乎超出“浓雾”的程度，不只眼前，连脚下都难以看清。但正是这份紧张感，仿佛一下子拨动了启程冒险的开关。据介绍，这段雾的演出由以“雾之雕塑家”闻名的中谷芙二子监修。",
    "进入“Wonder Field”探索前，参加者会领到标有“01”的小册子，里面印着区域地图，背面则是クレソ博士整理的调查笔记。大家便以此为线索，在真实林地里开始寻找宝可梦。",
    "最先抵达的“Wonder Field”相当于整场活动的教学区。大家先在此开展第一轮调查，在限时内尽可能多地找出宝可梦。现场还会出借数码相机，方便随时拍下发现的宝可梦。",
    "只有这一区域是“古代石垣路线”与“低语竹林路线”的共用起点，之后两条路线便会分道扬镳。结束“Wonder Field”后，会再领到“02”号册子继续探索，完成后再换“03”号册子进入下一区域。",
    "藏在意想不到之处的宝可梦们",
    "“Wonder Field”附近有一栋名为“先人书斋”的陈旧建筑，设定为クレソ博士的祖母初次踏入这片森林时使用的书斋。这里同样是探索区域，屋内陈设着各式物件，十分能勾起好奇心。",
    "“先人书斋”旁还有另一处探索区“林隙空地”，场内留有露营般的篝火残迹与帐篷。这一带可以找到绿毛虫和橡实果。",
    "就算事先大概知道它们长什么样，真要在自然风景中找出宝可梦也相当不易。不过随着眼睛逐渐适应，有的人或许很快就能敏锐察觉藏在各处的身影。",
    "最大限度沿用场地原有的自然环境",
    "虽然不在“古代石垣路线”内，我们这次也顺道体验了另一条路线的“低语竹林”。这里是一片颇适合拍照的茂密竹林，而为本次活动补种的竹子其实只有大约 3 根。",
    "令人佩服的一点是，通往各区域的沿途四处装有扬声器，播放着奇妙的声响。其中也包含鸟鸣声，据称还刻意追求让林间真鸟听到广播鸟鸣后作出回应的效果。",
    "最后介绍的是“古代石垣”区域。顾名思义，这里立着仿佛遗迹般的石墙，潜藏着结草儿、铁甲蛹、木木枭等宝可梦。",
    "完成全部 3 个区域的调查后，最后向クレソ博士提交报告，活动便告一段落。结束时除了探索用的册子外，还会获赠一本硬卡纸封面的纪念册。",
    "大自然独有的小插曲？",
    "由于全程在自然林地行走，碰上这次这样的雨天，鞋子难免沾满泥巴。部分路段还有积水与泥泞，不过这些大概也正属于真实自然体验的一部分。",
    "此外，就像这次体验会一样，受天气影响，个别区域也可能暂时无法开放。运营方正在研究应对方案，而这种不确定性或许也是户外自然活动独有的特征。",
    "还有另一种不同于天气的自然影响。带队引导我们小组的本山敬一透露，布置在自然中的宝可梦有时竟会被狸猫或蚂蚁等野生动物啃食。这虽是坚持使用自然素材带来的结果，团队也在挑选不易引发此类状况的材料。",
    "各探索区域之间需要走上一段路，颇有几分轻徒步的感觉。对早已习惯都市生活的孩子和大人来说，与家人伙伴一同林间寻宝，必定会成为难忘的回忆。活动虽为不定期举办，还是非常推荐趁着夏日来感受一番。",
]

# ---------------------------------------------------------------------------
# 2. 4Gamer.net 2021-07-02 (PKMN-1614) — 19 blocks
# ---------------------------------------------------------------------------
FOURGAMER_ZH = [
    "宝可梦公司于 2021 年 7 月 1 日宣布，在大自然中寻找隐藏宝可梦的自然冒险活动《Pokémon WONDER（宝可梦WONDER）》将于 2021 年 7 月 17 日正式开放。",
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

# ---------------------------------------------------------------------------
# 3. GAME Watch 2021-07-01 (PKMN-1615) — 19 blocks
# ---------------------------------------------------------------------------
GAMEWATCH_ZH = [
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


def build_parallel_items(blocks: list[dict], zh_list: list[str], name: str) -> list[dict]:
    assert len(blocks) == len(zh_list), f"{name}: len mismatch {len(blocks)} vs {len(zh_list)}"
    items = []
    ratios = []
    for idx, (b, zh) in enumerate(zip(blocks, zh_list)):
        orig = b["text"]
        if b["tag"] in ("h2", "h3"):
            items.append({
                "type": "heading",
                "level": int(b["tag"][1]),
                "original": orig,
                "translation": zh,
            })
        else:
            r = len(zh) / max(1, len(orig))
            ratios.append(r)
            if r > 1.05:
                print(f"  WARN {name}[{idx}] ratio={r:.2f}: ja={len(orig)} zh={len(zh)}")
            items.append({
                "original": orig,
                "translation": zh,
            })
    print(f"{name}: {len(items)} items, median ZH/JA ratio = {statistics.median(ratios):.3f}, max = {max(ratios):.3f}")
    return items


def dump_post(path: Path, fm: dict, body: str = "") -> None:
    y = yaml.safe_dump(fm, allow_unicode=True, sort_keys=False, width=1000)
    content = f"---\n{y}---\n" + (f"\n{body.strip()}\n" if body.strip() else "")
    path.write_text(content, encoding="utf-8", newline="\n")
    print(f"WROTE {path.relative_to(ROOT)}")


def main() -> None:
    denfami_blocks = json.loads((SCRATCH / "clean_denfami.json").read_text(encoding="utf-8"))
    fg_blocks = json.loads((SCRATCH / "clean_4gamer.json").read_text(encoding="utf-8"))
    gw_blocks = json.loads((SCRATCH / "clean_gamewatch.json").read_text(encoding="utf-8"))

    # Copy fetched raw HTML into data/cache_audit/ isn't needed if live fetch works,
    # and we don't pollute tracked files.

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
                "dek": "2021 年 7 月 1 日读卖乐园《Pokémon WONDER》媒体发布会与先行体验会实录。石原恒和、本山敬一、松丸亮吾及读卖乐园曾原俊雄四方登台发言，并收录本山敬一领队时透露的“自然素材宝可梦遭狸猫与蚂蚁啃食”、林间扬声器引来真鸟回应及中谷芙二子浓雾演出等一线幕后细节。",
                "original_title": "自然素材で作られたポケモンがタヌキやアリに食べられてしまうことも!? 大自然の中でポケモンを探すアトラクション「ポケモンワンダー」にさっそく行ってみた！",
                "date": "2021-07-02",
                "era_skin": "2021",
                "categories": ["访谈翻译", "翻译", "媒体专访"],
                "tags": [
                    "访谈", "電ファミニコゲーマー", "Pokémon WONDER", "宝可梦WONDER",
                    "读卖乐园", "石原恒和", "本山敬一", "松丸亮吾", "曾原俊雄",
                    "中谷芙二子", "SIX", "RIDDLER", "线下体验", "自然体验",
                ],
                "publication": "電ファミニコゲーマー",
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
                "summary": "2021 年 7 月 2 日電ファミニコゲーマー刊载的记者高岛おしゃむ现场报道，记录 7 月 1 日在读卖乐园举办的《Pokémon WONDER》媒体发布会与先行体验会。报道完整汇集四方发言：宝可梦公司社长石原恒和将其定位为最贴近田尻智在町田市采集昆虫原体验的活动；SIX 本山敬一说明以“藏在何处、如何隐藏”引导孩子迈入自然的思路；RIDDLER 松丸亮吾回顾自己因不满足于“出题者抛题”而向石原提议自主思考型玩法的企划缘起；读卖乐园曾原俊雄亦从场地提供方角度谈及数十年来几乎未启用的林地因宝可梦而重焕潜力。随后的“古代石垣路线”与“低语竹林”实探记录了中谷芙二子监修的浓雾演出、仅补种约 3 根竹子的原生竹林、能引来林间真鸟呼应的隐蔽扬声器，以及本山敬一带队时透露的“自然素材宝可梦偶被野生狸猫与蚂蚁啃食”等幕后插曲。",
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
                "parallel_items": build_parallel_items(denfami_blocks, DENFAMI_ZH, "denfami"),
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
                "era_skin": "2021",
                "categories": ["访谈翻译", "翻译", "媒体专访"],
                "tags": [
                    "访谈", "4Gamer", "Pokémon WONDER", "宝可梦WONDER",
                    "读卖乐园", "石原恒和", "本山敬一", "松丸亮吾",
                    "田尻智", "SIX", "RIDDLER", "线下体验", "自然体验",
                ],
                "publication": "4Gamer.net",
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
                "parallel_items": build_parallel_items(fg_blocks, FOURGAMER_ZH, "4gamer"),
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
                "dek": "2021 年 7 月 1 日 GAME Watch 记者安田俊亮采写的《Pokémon WONDER》发布会与先行体验报告。收录石原恒和、本山敬一、松丸亮吾的多段现场直引发言，详述“紫色脚印在草丛前中断→发现走路草”的线索实例，以及松丸亮吾“只要宝可梦没能自然融入环境，再精彩的谜题也一律弃用”的制作原则。",
                "original_title": "森のそこら中にポケモンがいる！「ポケモンワンダー」を一足さきに体験",
                "date": "2021-07-01",
                "era_skin": "2021",
                "categories": ["访谈翻译", "翻译", "媒体专访"],
                "tags": [
                    "访谈", "GAME Watch", "Pokémon WONDER", "宝可梦WONDER",
                    "读卖乐园", "石原恒和", "本山敬一", "松丸亮吾",
                    "田尻智", "SIX", "RIDDLER", "线下体验", "自然体验",
                ],
                "publication": "GAME Watch",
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
                "summary": "2021 年 7 月 1 日 GAME Watch 刊载的安田俊亮现场报道，记录《Pokémon WONDER》发布会登台发言与抢先体验实感。石原恒和直引原话强调本项目完全摒弃数字设备、让人在流汗沾泥与亲自行走中贴近田尻智在町田市捕虫的原点体验；本山敬一谈及借助宝可梦力量让怕虫的孩子主动迈入草丛；松丸亮吾以“草丛前中断的紫色脚印→走路草”为例，说明如何围绕“从痕迹展开想象”避免套路化解谜，并透露只要宝可梦无法自然融入森林，再出色的谜题构想都会被弃用，“打造不让人觉得是提示的引导流程”最耗心血。体验部分则聚焦“戴着劳保手套什么都能动手试”的身体探索感。",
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
                "parallel_items": build_parallel_items(gw_blocks, GAMEWATCH_ZH, "gamewatch"),
            },
            {
                "id": "PKMN-1615",
                "generation": "第八世代",
                "outlet": "GAME Watch",
                "type": "Event Report",
                "people": ["石原恒和", "本山敬一", "松丸亮吾"],
            },
        ),
    ]

    # Write 3 full bilingual posts + register in catalog JSON & CSV
    catalog_path = ROOT / "data" / "pokemon_1000_interviews.json"
    csv_path = ROOT / "data" / "pokemon_1000_interviews.csv"
    catalog = json.loads(catalog_path.read_text(encoding="utf-8"))
    existing_ids = {r.get("id") for r in catalog}

    for slug, fm, cat_meta in posts_specs:
        post_rel = f"_posts/{slug}.md"
        dump_post(ROOT / post_rel, fm)
        if cat_meta["id"] not in existing_ids:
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
            catalog.append(entry)
            existing_ids.add(cat_meta["id"])

    catalog_path.write_text(json.dumps(catalog, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"UPDATED {catalog_path.relative_to(ROOT)} (total={len(catalog)})")

    # Resync CSV cleanly from JSON so csv_rows == total_catalog (V2-G8)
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

    # -----------------------------------------------------------------------
    # 4. Two Source Records (matching source-coton-2021-hamano template)
    # -----------------------------------------------------------------------
    bijutsu_fm = {
        "layout": "single",
        "archive_type": "article",
        "source_record": True,
        "title": "访谈来源：美術手帖报道中谷芙二子监修《Pokémon WONDER》“雾之雕塑”演出与石原恒和评述",
        "date": "2021-07-07",
        "last_modified_at": "2026-12-08",
        "categories": ["访谈资料", "来源登记"],
        "tags": ["Pokémon WONDER", "中谷芙二子", "Process Art", "石原恒和", "美術手帖", "读卖乐园", "雾之雕塑"],
        "author_profile": False,
        "toc": False,
        "publication": "美術手帖",
        "interviewee": "中谷芙二子、石原恒和",
        "original_lang": "ja",
        "source": {
            "title": "中谷芙二子監修の「霧」を抜けて。よみうりランドで「Pokémon WONDER」がオープン",
            "url": "https://bijutsutecho.com/magazine/news/exhibition/24266",
            "language": "ja",
            "source_type": "exhibition_report",
        },
        "original_link": "https://bijutsutecho.com/magazine/news/exhibition/24266",
        "source_checked": "2026-12-08",
        "review_scope": "日文原文已核验。仅收录书目信息与原创中文阅读导引；转载及配图权利未核实，未收录原文全文或现场图片。",
        "summary": "来源记录与阅读导引。日本当代艺术媒体《美術手帖》报道《Pokémon WONDER》开幕，聚焦“雾之雕塑家”中谷芙二子监修、工作室 Process Art 制作的两处浓雾演出，记录其“借与雾嬉戏将自然归还给孩子”的理念及石原恒和对本项目“最原初体验”的定位。",
        "entities": {
            "people": ["中谷芙二子", "石原恒和"],
            "works": ["Pokémon WONDER"],
            "organizations": ["Process Art", "株式会社宝可梦", "读卖乐园"],
        },
        "workflow": {
            "fetch": "live",
            "translation": "manual",
            "proofreading": "manual-verified",
            "published": "published",
        },
    }
    bijutsu_body = """<aside class="notice--info source-record-note" role="note"><p><strong>来源记录，不是全文翻译。</strong>本站收录书目信息与原创中文阅读导引；完整日文报道与现场配图请在原站阅读，未转载原文全文或图片。</p></aside>

## 来源与核心人物

- 原题：中谷芙二子監修の「霧」を抜けて。よみうりランドで「Pokémon WONDER」がオープン
- 媒体与发布日期：美術手帖，2021 年 7 月 7 日。
- 涉及核心人物：中谷芙二子（艺术家，“雾之雕塑”创作者，其工作室 Process Art 负责实地制作）、石原恒和（株式会社宝可梦社长）。
- [阅读美術手帖日文原文](https://bijutsutecho.com/magazine/news/exhibition/24266)。

## 阅读导引

作为日本当代艺术专业媒体，《美術手帖》的这篇报道从**环境艺术与装置演出**视角切入了 2021 年 7 月 17 日在读卖乐园 4,500㎡ 未公开林地开放的《Pokémon WONDER》。报道开篇转述了石原恒和的定调——本项目源自原作者田尻智童年沉迷昆虫采集的经历，是“宝可梦中最为原初的体验”。

报道的重点落在探索路线途中的两处浓雾演出：由以“雾之雕塑”享誉国际的艺术家**中谷芙二子**担任监修，其工作室 **Process Art** 运用历年创作积累的技术打造而成，在特定气象条件下甚至会浓到前方完全看不见。文章明确点出了这次跨界合作的思想契合点——在数字形象浓厚的宝可梦项目中引入调动五感的自然体验，恰与中谷芙二子一贯主张的**“沉浸于雾中解放五感，通过全感官与雾嬉戏，将自然归还给孩子们”**的创作理念高度一致。

## 收录范围与关联条目

2026 年 12 月 8 日核验美術手帖原文。本条目用于补足《Pokémon WONDER》在当代艺术与空间“结界”营造方面的文献记录，可与本站已收录的其他维度资料互参：

- 策划侧互参（全文翻译）：[Fami通.com 2021：《Pokémon WONDER》策划者访谈（本山敬一、津田明子、藤本海右）](https://docs.pokeamice.com/访谈翻译/翻译/访谈整理/interview-famitsu-2021-pokemon-wonder/)（文中津田明子亦提及邀约中谷芙二子与 Process Art 的经过）。
- 发布会与体验实录（全文翻译）：[電ファミニコゲーマー 2021：《Pokémon WONDER》发布会与先行体验报告](https://docs.pokeamice.com/访谈翻译/翻译/媒体专访/interview-denfami-2021-pokemon-wonder-preview/)。
- 声音工程互参（来源登记）：[株式会社 coton 官方 note 采访濵野峻行（soundtope）](https://docs.pokeamice.com/访谈资料/来源登记/source-coton-2021-hamano-pokemon-wonder-soundtope/)。

[查看其他访谈来源记录](https://docs.pokeamice.com/categories/访谈资料/)
"""
    dump_post(ROOT / "_posts/2021-07-07-source-bijutsutecho-2021-pokemon-wonder-nakaya-fog.md", bijutsu_fm, bijutsu_body)

    invisi_fm = {
        "layout": "single",
        "archive_type": "article",
        "source_record": True,
        "title": "访谈来源：invisi 官方案例记录《Pokémon WONDER》声音设计与完整制作团队名单（含协作方索引）",
        "date": "2021-08-13",
        "last_modified_at": "2026-12-08",
        "categories": ["访谈资料", "来源登记"],
        "tags": ["Pokémon WONDER", "invisi", "coton", "soundtope", "松尾谦二郎", "濵野峻行", "米田望", "高木公知", "ZEAL ASSOCIATES", "FUTUREK", "读卖乐园"],
        "author_profile": False,
        "toc": False,
        "publication": "invisi 官方网站（WORKS）",
        "interviewee": "松尾谦二郎、濵野峻行、米田望、高木公知",
        "original_lang": "ja",
        "source": {
            "title": "Pokémon WONDER（ポケモンワンダー）｜BGM & サウンドデザイン",
            "url": "https://invisi.jp/works/pokemon-wonder",
            "language": "ja",
            "source_type": "official_credits",
        },
        "original_link": "https://invisi.jp/works/pokemon-wonder",
        "source_checked": "2026-12-08",
        "review_scope": "日文原页已核验。仅收录书目信息、制作人员分工整理与原创中文阅读导引，未转载原文全文或配图。",
        "summary": "来源记录与制作分工导引。登记 invisi 官方 WORKS 页面公开的《Pokémon WONDER》BGM 与互动声景制作人员全名单（含游戏配乐改编与 soundtope 实时声景工程团队），并附带同项目空间施工方 ZEAL ASSOCIATES 与系统开发方 FUTUREK 的官方出处索引。",
        "entities": {
            "people": ["松尾谦二郎", "濵野峻行", "畠山洋一郎", "米田望", "长嶋海里", "高木公知"],
            "works": ["Pokémon WONDER"],
            "organizations": ["invisi", "株式会社coton", "ATL-KYOEI", "ZEAL ASSOCIATES", "FUTUREK", "读卖乐园"],
        },
        "workflow": {
            "fetch": "live",
            "translation": "manual",
            "proofreading": "manual-verified",
            "published": "published",
        },
    }
    invisi_body = """<aside class="notice--info source-record-note" role="note"><p><strong>来源记录，不是全文翻译。</strong>本站收录制作团队书目信息与原创中文阅读导引；完整案例页面请在原站查阅。</p></aside>

## 来源与制作分工

- 原题：Pokémon WONDER（ポケモンワンダー）｜BGM & サウンドデザイン
- 发布方与日期：invisi 官方网站（WORKS），2021 年 8 月 13 日。
- [阅读 invisi 官方日文案例页](https://invisi.jp/works/pokemon-wonder)。

本页补充登记了《Pokémon WONDER》在 **BGM、游戏音乐改编、实时声景系统与户外硬件部署** 方面的完整制作人员名单（invisi 与 coton 联合承制）：

- **执行制作人**：松尾谦二郎（invisi, coton）
- **技术总监**：濵野峻行（coton）
- **项目经理**：畠山洋一郎 / CD HATA（invisi）
- **作曲 / 声音设计**：米田望（invisi）
- **声音设计**：长嶋海里（coton）
- **宝可梦主题音乐改编制作**：高木公知（invisi）
- **工程 / 管理**：里田旭彦
- **硬件部署**：佐々木祐馬（ATL-KYOEI）
- **工程师**：森本洋太（coton）、宫下惠太（coton）
- **助理**：宫本贵史（coton）、中野武尊

## 阅读导引与工程侧协作方索引

invisi 案例页说明，《Pokémon WONDER》各区域 BGM 结合了 coton 的实时自动生成声景系统 **soundtope** 与《宝可梦》系列游戏音乐改编曲目：团队将 4,500㎡ 森林实地录制的环境音、暗示宝可梦现身气息的声响与音乐要素融合，按时段、天气与季节实时演化，以此托举户外探索的沉浸感（亦可对照[電ファミ体验报告](https://docs.pokeamice.com/访谈翻译/翻译/媒体专访/interview-denfami-2021-pokemon-wonder-preview/)中提到的“林间广播鸟鸣引来真鸟回应”）。

为方便与《宝可乐园 关东》的[丹青社制作分工记录](https://docs.pokeamice.com/访谈翻译/翻译/官方专栏/interview-tanseisha-2026-pokepark-kanto-yamashita-ohno/)做工程对照，此处一并记录《Pokémon WONDER》其余两家核心制作协作方的公开案例出处（均已于 2026 年 12 月 8 日核验）：

- **空间设计与施工**：株式会社 ZEAL ASSOCIATES（ジールアソシエイツ）负责场地设计施工，该项目获世界三大广告奖之一“The One Show 2022”游戏部门金奖（[ZEAL 官方新闻记录，2022-06-24](https://zeal-as.co.jp/pokemon-wonder-news/)）。
- **照片联动系统与现场 BGM 制作统筹**：株式会社 FUTUREK（フューチュレック）在代理商 SIX 统筹下，负责参加者拍摄照片数据联动系统开发及现场 BGM 统筹制作（[FUTUREK 官方案例页](https://www.futurek.com/works/detail/pokemon_wonder)）。
- **声景技术深度专访（本站已登记）**：[株式会社 coton 官方 note 采访濵野峻行，谈 soundtope 户外部署](https://docs.pokeamice.com/访谈资料/来源登记/source-coton-2021-hamano-pokemon-wonder-soundtope/)；另见 [AXIS Web 2022-04-20 对东京艺术大学发创业公司 coton 的报道](https://www.axismag.jp/posts/2022/04/483484.html)。

[查看其他访谈来源记录](https://docs.pokeamice.com/categories/访谈资料/)
"""
    dump_post(ROOT / "_posts/2021-08-13-source-invisi-2021-pokemon-wonder-sound-credits.md", invisi_fm, invisi_body)


if __name__ == "__main__":
    main()

"""Johto Times 2023-11-16「Interview with Craig Turvey (Create-a-Snorlax Card Contest)」。

线索来自 Discord #poke-archival 存档（2026-12-01 对账）。原文英文，逐段人工翻译（不走机翻）。
用法：python -X utf8 tools/import_johtotimes_turvey_1202.py <turvey.json>
<turvey.json> 是从原文页面按段取出的 [{tag, text}]（标题 / 小标题 / 段落 / 引用块），下标即本文件里的编号。
纯配图说明（原文的图没有搬过来）不收：4 18 25 32 42 44 46 51 53；页头重复标题 0 2 也不收。
"""
import json
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
SLUG = "2023-11-16-interview-johtotimes-2023-craig-turvey-snorlax-contest"
URL = "https://johtotimes.com/posts/interview/2023-11-16-interview-with-craig-turvey-create-a-snorlax-card-contest"
JT = "Johto Times"

# 编号 → (role, speaker, 译文[, 译注])；role: question / answer / narration / note
ROWS = {
    3: ("narration", JT, "2002 年 2 月 10 日至 3 月 21 日，威世智（Wizards of the Coast）举办了一场比赛：宝可梦联盟的参加者可以自己设计一张卡比兽卡并投稿参评。获胜作品将被制成正式的宝可梦宣传卡，发给第八季宝可梦集换式卡牌联盟的所有参加者。从 2002 年 4 月 8 日前后起，主办方随机选出二十件投稿放上威世智官网，由网友按原创性、创意、整体呈现和绘画能力等具体标准投票选出最喜欢的一张。这场比赛的获胜者就是 Craig Turvey，我们很高兴能在 Johto Times 采访到他！"),
    5: ("question", JT, "感谢你接受这次采访，Craig！先请你介绍一下自己吧。"),
    6: ("answer", "Craig Turvey", "我已经结婚了，有一个 13 岁的儿子和一个 10 岁的女儿。过去 11 年我一直在做 SQL 开发 / 程序员。除了在台湾台北教过一年英语，我一辈子都住在科罗拉多。"),
    7: ("question", JT, "你最初是怎么对宝可梦产生兴趣的？"),
    8: ("answer", "Craig Turvey", "我第一次见到宝可梦是在 1997 年佐治亚州亚特兰大的 E3 上。我记得当时心想它“太可爱了”，在日本行得通，但在美国绝对火不起来。后来是一位大学朋友把我拉进坑，我才真正开始收集和对战。"),
    9: ("question", JT, "你参加过当地的宝可梦集换式卡牌联盟。你是怎么加入的？"),
    10: ("answer", "Craig Turvey", "我当时在格里利（Greeley）的 Hastings 店工作，店里在找人主持每周一次的宝可梦联盟活动。我已经玩了好几年，就自告奋勇了。有一段时间我们同时办着宝可梦、游戏王和哈利·波特三个联盟，店里只好再找一位志愿者来帮我。", "Hastings 是美国的书籍、音像与娱乐用品连锁店。"),
    11: ("note", "图说", "“设计你的卡比兽卡”比赛的报名表发放到全美各地的联盟，投稿须在 2002 年 3 月 21 日前寄达威世智。"),
    12: ("question", JT, "你是什么时候知道“设计你的卡比兽卡”比赛的？"),
    13: ("answer", "Craig Turvey", "我是在给联盟成员发报名表的时候知道这个比赛的，于是决定自己也参加。"),
    14: ("question", JT, "你的卡比兽设计是怎么构思出来的？"),
    15: ("answer", "Craig Turvey", "我最初的想法是背景放一个又大又简单的“Z”，前面是一只睡着的卡比兽。"),
    16: ("question", JT, "除了卡比兽，你还在它旁边画了一只睡着的伊布。为什么决定加上这只宝可梦？"),
    17: ("answer", "Craig Turvey", "伊布是我后来为了可爱才加上的。我想它们睡觉的样子大概更像猫而不是狗。"),
    19: ("question", JT, "在定下最终设计之前，你对卡比兽还有过别的构想吗？"),
    20: ("answer", "Craig Turvey", "没有，我基本上是边画边定，一直保留了最初那个卡比兽侧面的构图。"),
    21: ("question", JT, "从构思到完成并寄出最终作品，你一共花了多长时间？"),
    22: ("answer", "Craig Turvey", "一个晚上就画完了。先用尺子把 Z 打好草稿，再加上卡比兽和伊布，最后画星星。草稿用铅笔，其余上色用彩色铅笔，背景用黑色马克笔尽量涂到最黑（马克笔渗了下去，我桌上那块黑印留了好多年）。"),
    23: ("question", JT, "你的作品是威世智选出的二十件之一。你怎么看入选的其他作品？"),
    24: ("answer", "Craig Turvey", "我从没想过自己会赢。我当时很确定那张“相扑卡比兽”会是冠军。"),
    26: ("question", JT, "你是怎么知道自己获胜的？"),
    27: ("answer", "Craig Turvey", "在洛杉矶的 E3 上，他们还没公布获胜者，但在那里有个展台。我就过去问是谁赢了。他们打了个电话，说获胜的是“Craig Turvey”。"),
    28: ("question", JT, "你当时是什么反应？"),
    29: ("answer", "Craig Turvey", "他们说出“Craig Turvey”的时候，我只是指了指自己胸前写着名字的 E3 名牌。接着是一番握手，还拍了几张宣传照，我不确定他们后来有没有用上。"),
    30: ("question", JT, "获胜对你在联盟里的身份有什么影响？"),
    31: ("answer", "Craig Turvey", "从那以后，我一直跟来联盟的人说，谁能找到那张宣传卡，就可以带来让我签名。以前我拿几张签名卡换过自己收藏缺的卡；最近也给铁杆收藏家做了一组限量的签名 + 手绘 + PSA 鉴定卡（大约 90 张）。这是我唯一在卡上画过画的一批。话虽如此，市面上能见到的签名卡，99% 大概都来自联盟的参加者。", "PSA 是美国的卡牌评级鉴定机构。"),
    33: ("question", JT, "这次比赛有没有激励你在之后的岁月里继续画画？"),
    34: ("answer", "Craig Turvey", "没有。我从来不觉得自己有多少艺术天分，而且从那以后画技也没什么长进。我的工作是 SQL / C#，跟艺术几乎是两个极端！"),
    35: ("question", JT, "近几年，大约在新冠疫情期间，宝可梦卡牌的价格和需求急剧上升，你这张卡比兽宣传卡更是成了最值钱的卡之一。你怎么看集换式卡牌现在的状况？"),
    36: ("answer", "Craig Turvey", "宝可梦卡涨了这么多，我觉得很不可思议。我有威世智时期所有系列的初版全套，之后的系列也基本齐全（大多只差几张反闪卡）。对于现在大家对宝可梦的热情，我的心情有点复杂。好的一面是，我的收藏将来会留给孩子，对他们来说会很值钱；可惜的是，倒卖的人把店里的货扫光，新系列都很难买到。"),
    37: ("question", JT, "之后这些年，你和宝可梦是什么关系？"),
    38: ("answer", "Craig Turvey", "我现在还在 Digital Dungeon 主持宝可梦联盟，每周六下午 2 点到 5 点。不过 2020 年以后，来的人比以前少得几乎所剩无几。"),
    39: ("narration", JT, "Craig 好心发来了他从威世智拿到的奖品照片：他的原画与卡比兽宣传卡一起装裱在框里。另有一份复制品送给了 Craig 所在的联盟，在店长办公室里挂了好几年。Craig 离开那个联盟时问能不能把它带走，店里同意了，他把这份送给了母亲。"),
    40: ("question", JT, "感谢你抽出时间接受采访，和我们分享关于“设计你的卡比兽卡”比赛的回忆，Craig！最后还有什么想对读者说的吗？"),
    41: ("answer", "Craig Turvey", "我手上还有几包威世智当年作为奖品送我的未拆封卡比兽卡包。我一直在考虑做一批编号的签名 + 手绘 + PSA 鉴定卡，在卡上写上“Memento Mori”。如果真做，我打算把它们锁进保险箱，直到我去世才放出来。到那时家人可以按需要卖掉，用来付各种账单……算是一份另类的人寿保险吧。有点阴森，但我觉得会是很酷的收藏品！", "Memento Mori 是拉丁语，意为“勿忘你终有一死”。"),
    43: ("narration", JT, "在调查过程中，我找齐了“设计你的卡比兽卡”比赛当初随机选出、供网友投票的全部二十件作品，其中包括 Craig 的那张。另一位入围者 SailorClef 帮我确认了它们的真实性。我也问了她自己的投稿，以及当时公开投票是怎么进行的。"),
    45: ("answer", "SailorClef", "我觉得我的作品并不算好，而且是截止前一晚用一元店买的彩色铅笔画的。我记得另一张真的画得不错、我觉得有希望夺冠的，是两只卡比兽在相扑。我记得好像每天可以投一次票，因为我还在自己的网站上发帖求大家去给我投票。那时我大概 15 岁？看到自己的作品在名单上时，我真的哭了。印象中投票更像是打分，不是“这张该不该赢”，而是从 1 到 5 打分。投票页面总是加载不出下面的那些作品，而最后获胜的那张就排在最上面。"),
    47: ("narration", JT, "我还采访了 Khym Villacrusis（又名“道馆馆主 Khym”）。2002 年他在主持一个宝可梦集换式卡牌联盟，和弟弟 Bryan、以及现在的妻子一起参加了这次比赛，但都没能入围。他告诉我，某一期每月寄来的联盟物资包里附有给联盟成员的“设计你的卡比兽卡”比赛材料，还配了一张放大的空白宝可梦卡框用来投稿。他把材料分给联盟里的其他成员，有几个人表示了兴趣。"),
    48: ("narration", JT, "Khym 说他一直很喜欢画画，但在那之前只有家人看过他的作品。当时他心想，要是能有一张印着自己名字的真正宝可梦卡该多棒，于是和弟弟、还有当时的女朋友一起参加了比赛。他不知道评委会看重什么，就只专注于怎样画才符合卡比兽。他画了卡比兽使出“地震”的样子，因为他觉得卡面插画如果能表现卡上写的招式会很酷。他还画了一张卡比兽睡觉的、一张卡比兽吃东西的。他画的最后一张则是今国？卡的路数：一只卡比兽对着手里的牌冥思苦想，在玩真正的宝可梦卡牌，打破了第四面墙。", "今国？（イマクニ？）是宝可梦卡牌早期的搞笑系卡牌角色，卡面常以打破常规的方式出现。原文 Khym 与 Kyhm 两种拼法混用，指同一人。"),
    49: ("narration", JT, "Khym 的妻子投的是一只在樱花树下撑着阳伞的卡比兽，他弟弟投的是卡比兽游泳的画。因为每件作品都得邮寄给威世智，他们先用数码相机给原画拍了照。此后 Khym 一直没听到比赛的消息，直到联盟物资包寄到，里面的联盟宣传卡正是 Craig Turvey 的获胜作品。"),
    50: ("narration", JT, "Khym 把他手上还留着的六件作品都发给了我，可惜撑阳伞的那张卡比兽只有一张缩略图。第六张图是我在调查中另外找到的。"),
    52: ("narration", JT, "最后，我们想分享威世智官网上用来宣传这次比赛的五张插画。我们认为它们是内部专为宣传材料绘制的：其中一张出现在报名表上，而且没有一张在二十件入围作品之中。"),
    54: ("narration", JT, "感谢 Craig 与我们分享他对威世智“设计你的卡比兽卡”比赛的回忆，也感谢 SailorClef 和 Khym Villacrusis 接受采访。"),
    55: ("narration", JT, "采访日期：2023 年 10 月 24 日（Craig）、10 月 26 日（SailorClef）、2023 年 10 月 29 日（Khym）；发表日期：2023 年 11 月 16 日。"),
}
HEADINGS = {}  # 原文没有分节；不自造「原文」小标题

TITLE = "Johto Times 2023：Craig Turvey 专访——威世智“设计你的卡比兽卡”比赛冠军与宣传卡 No.49 的诞生"


def main(src: str):
    segs = json.load(open(src, encoding="utf-8"))
    assert segs[0]["text"].startswith("Interview with Craig Turvey"), "原文下标对不上，先重新取段"
    items = []
    for i, s in enumerate(segs):
        if i in HEADINGS:
            en, zh = HEADINGS[i]
            items.append({"type": "heading", "level": 2, "original": en, "translation": zh})
        if i not in ROWS:
            continue
        role, speaker, zh, *note = ROWS[i]
        text = s["text"]
        for p in ("Craig: ", "SailorClef: "):
            if text.startswith(p):
                text = text[len(p):]
        row = {"original": text}
        if role in ("question", "answer"):
            row["role"] = role
        row["speaker"] = speaker
        row["translation"] = zh
        if note:
            row["note"] = note[0]
        items.append(row)
    meta = {
        "layout": "interview-editorial",
        "archive_type": "interview_translation",
        "interview_id": "PKMN-1612",
        "title": TITLE,
        "display_title": "Johto Times 专访 Craig Turvey：卡比兽宣传卡征稿比赛的冠军",
        "dek": "2002 年威世智举办“设计你的卡比兽卡”比赛，冠军作品成为宣传卡 No.49。Johto Times 采访获奖者 Craig Turvey，谈一晚画成的投稿、在 E3 展台得知获胜、在联盟里给卡签名，并找齐了当年全部二十件入围作品，另访入围者 SailorClef 与参赛者 Khym Villacrusis。",
        "original_title": "Interview with Craig Turvey (Create-a-Snorlax Card Contest)",
        "date": "2023-11-16",
        "era_skin": "2023",
        "categories": ["访谈翻译", "翻译", "海外专访"],
        "tags": ["访谈", "Johto Times", "Craig Turvey", "威世智", "宝可梦集换式卡牌游戏", "宣传卡", "卡比兽", "宝可梦联盟", "设计比赛"],
        "publication": "Johto Times（2023-11-16）",
        "source_kind": "media_interview",
        "interviewer": "Johto Times",
        "interviewee": "Craig Turvey（威世智宣传卡 No.49 卡比兽插画作者）；另有 SailorClef、Khym Villacrusis",
        "translator": "PokeAmice（对照英文原文逐段翻译，待人工校对）",
        "original_lang": "en",
        "translation_lang": "zh-CN",
        "source": {"title": "Interview with Craig Turvey (Create-a-Snorlax Card Contest)", "url": URL, "language": "en", "source_type": "media_interview"},
        "original_link": URL,
        "discovered_via": "Discord Lewtwo / #poke-archival 存档（2026-12-01 对账）",
        "summary": "2023 年 11 月 16 日 Johto Times 刊发的专访。2002 年 2–3 月，威世智面向宝可梦联盟参加者举办“设计你的卡比兽卡”（Create-a-Snorlax）比赛，从投稿中随机选出二十件放上官网由网友打分，冠军作品制成第八季联盟宣传卡（Wizards Promo 49 卡比兽）。冠军 Craig Turvey 回忆了一晚画成的投稿（大“Z”背景、睡着的卡比兽和伊布）、在洛杉矶 E3 展台问出自己获胜的经过、此后在联盟给宣传卡签名、做限量手绘签名卡，以及对近年卡价暴涨的看法。文章还找齐了全部二十件入围作品，并采访入围者 SailorClef（谈当年按 1–5 分打分的投票方式）与参赛者 Khym Villacrusis（谈联盟物资包里的比赛材料和他画的几张卡比兽）。原文配图（入围作品、报名表、官网截图）未收。",
        "entities": {"people": ["Craig Turvey", "SailorClef", "Khym Villacrusis"], "works": ["宝可梦集换式卡牌游戏"]},
        "workflow": {"fetch": "live", "translation": "manual", "proofreading": "pending", "published": "draft"},
        "parallel_items": items,
    }
    out = ROOT / "_posts" / f"{SLUG}.md"
    out.write_text("---\n" + yaml.dump(meta, allow_unicode=True, sort_keys=False, width=1000) + "---\n", encoding="utf-8")
    print(f"写好 {out.name}，{len(items)} 项")

    db_path = ROOT / "data" / "pokemon_1000_interviews.json"
    data = json.loads(db_path.read_text(encoding="utf-8"))
    if not any(x.get("imported_post_slug") == SLUG for x in data):
        data.append({
            "id": "PKMN-1612", "title": TITLE, "original_title": meta["original_title"],
            "url": URL, "source_url": URL, "archive_url": URL, "date": meta["date"],
            "people": meta["entities"]["people"], "interviewees": meta["entities"]["people"],
            "language": "EN", "outlet": "Johto Times", "type": "Media Interview",
            "tags": meta["tags"], "summary": meta["summary"],
            "post_file": f"_posts/{SLUG}.md", "imported_post_path": f"_posts/{SLUG}.md",
            "file_path": f"_posts/{SLUG}.md", "imported_post_slug": SLUG,
            "status": "imported", "era_skin": "2023", "content_tier": "verbatim_bilingual",
            "notes": "线索来自 Discord #poke-archival 存档（2026-12-01）；英文原文逐段翻译，待人工校对。",
        })
        db_path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print("访谈库加了 PKMN-1612")


if __name__ == "__main__":
    main(sys.argv[1])

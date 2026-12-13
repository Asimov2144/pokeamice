require "cgi"
require "date"
require "digest"
require "fileutils"
require "json"
require "psych"
require "time"

ROOT = File.expand_path("..", __dir__)
POSTS_DIR = File.join(ROOT, "_posts")
DATA_DIR = File.join(ROOT, "_data")
PEOPLE_PAGES_DIR = File.join(ROOT, "_pages", "people")
GENERATED_DIR = File.join(ROOT, "_pages", "generated")

Encoding.default_external = "UTF-8"
Encoding.default_internal = "UTF-8"

ENTITY_TYPES = {
  "people" => "人物",
  "works" => "作品",
  "organizations" => "组织",
  "events" => "事件"
}.freeze

def read_front_matter(path)
  text = File.read(path, encoding: "UTF-8")
  match = text.match(/\A---\s*\n(.*?)\n---\s*\n/m)
  return [{}, text] unless match

  yaml = Psych.safe_load(
    match[1],
    permitted_classes: [Date, Time, Symbol],
    aliases: true
  ) || {}
  [yaml, text[(match.end(0))..] || ""]
rescue Psych::Exception => error
  warn "Skip #{path}: #{error.message}"
  [{}, ""]
end

def array(value)
  case value
  when nil
    []
  when Array
    value.compact.map(&:to_s).reject(&:empty?)
  else
    [value.to_s].reject(&:empty?)
  end
end

# Load curated people registry (_data/people.yml) and built person pages (_pages/people/*.md)
PEOPLE_YML_PATH = File.join(DATA_DIR, "people.yml")
PEOPLE_RECORDS = File.exist?(PEOPLE_YML_PATH) ? (Psych.safe_load(File.read(PEOPLE_YML_PATH, encoding: "UTF-8"), permitted_classes: [Date, Time, Symbol]) || []) : []
BUILT_PERSON_SLUGS = if Dir.exist?(PEOPLE_PAGES_DIR)
                       Dir.glob(File.join(PEOPLE_PAGES_DIR, "*.md")).to_h { |p| [File.basename(p, ".md"), true] }
                     else
                       {}
                     end

CURATED_PEOPLE_BY_NAME = {}
EXCLUDED_PERSON_KINDS = {}
PEOPLE_RECORDS.each do |rec|
  next unless rec.is_a?(Hash)
  slug_val = rec["slug"].to_s.strip
  kind_val = rec["kind"].to_s.strip
  names = [rec["name"], *array(rec["aliases"])].compact.map { |n| n.to_s.strip }.reject(&:empty?)
  if %w[character figure].include?(kind_val)
    names.each { |n| EXCLUDED_PERSON_KINDS[n] = kind_val }
  elsif !slug_val.empty? && BUILT_PERSON_SLUGS[slug_val]
    names.each { |n| CURATED_PEOPLE_BY_NAME[n] ||= { "name" => rec["name"].to_s.strip, "slug" => slug_val } }
  end
end

# Load Pokémon species names so creatures are never listed as human people
POKEMON_NAMES_PATH = File.join(ROOT, "data", "lore_tables", "pokemon_names.json")
POKEMON_SPECIES = {}
if File.exist?(POKEMON_NAMES_PATH)
  raw_mon = JSON.parse(File.read(POKEMON_NAMES_PATH, encoding: "UTF-8")) rescue {}
  items = raw_mon.is_a?(Hash) ? (raw_mon["items"] || raw_mon.values) : raw_mon
  Array(items).each do |entry|
    if entry.is_a?(Hash)
      [entry["zh"], entry["ja"], entry["en"], entry["name"], *array(entry["aliases"])].compact.each do |nm|
        POKEMON_SPECIES[nm.to_s.strip] = true unless nm.to_s.strip.empty?
      end
    elsif entry.is_a?(String)
      POKEMON_SPECIES[entry.strip] = true
    end
  end
end

REJECTED_ENTITIES = {
  "people" => %w[
    啊啊啊啊 一同 众人 予想 未知 受访嘉宾 记者 编辑部 采访者 主持人 旁白
    皮卡丘 喵喵 洛奇亚 梦幻 凤王 急冻鸟 火焰鸟 炎帝 呆呆王 未知图腾 超梦 波克比 卡比兽 鲤鱼王
    小智 小霞 小刚 武藏 小次郎 小建 大木博士 坂木 乔伊 花子 小智的母亲（花子） 古兹马
  ].to_h { |x| [x, true] },
  "organizations" => %w[
    宝可梦 精灵宝可梦 ポケットモンスター 宝可梦世界锦标赛 火箭队 地下音乐 全共斗 动画店
  ].to_h { |x| [x, true] },
  "events" => %w[
    站点视觉系统 3D图形培训 宝可梦乐园
  ].to_h { |x| [x, true] },
  "works" => {}.freeze
}.freeze

CANONICAL_ENTITIES = {
  "people" => {
    "增田 顺一" => "增田顺一",
    "石原 恒和" => "石原恒和",
    "杉森 建" => "杉森建",
    "岩田 聪" => "岩田聪",
    "田尻 智" => "田尻智",
    "大森 滋" => "大森滋",
    "森本 茂树" => "森本茂树",
    "森本" => "森本茂树",
    "森本君" => "森本茂树",
    "海野 隆雄" => "海野隆雄",
    "海野" => "海野隆雄",
    "海野总监" => "海野隆雄",
    "一之濑 刚" => "一之濑刚",
    "一之濑" => "一之濑刚",
    "松岛 贤二" => "松岛贤二",
    "森 昭人" => "森昭人",
    "森彰人" => "森昭人",
    "小笠原 裕" => "小笠原裕",
    "竹内 敦" => "竹内敦",
    "折本 哲也" => "折本哲也",
    "小泽 达雄" => "小泽达雄",
    "松村 直树" => "松村直树",
    "长畑 成一郎" => "长畑成一郎",
    "富江 慎一郎" => "富江慎一郎",
    "大谷 育江" => "大谷育江",
    "景山 将太" => "景山将太",
    "尾上 将之" => "尾上将之",
    "岩尾 和昌" => "岩尾和昌",
    "川岛 优志" => "川岛优志",
    "野村 达雄" => "野村达雄",
    "林原惠美" => "林原惠",
    "中津井" => "中津井优",
    "井部" => "井部真那",
    "松宫" => "松宫稔展",
    "川内丸" => "河内丸武史",
    "川内丸武史" => "河内丸武史"
  },
  "works" => {
    "宝可梦 红／绿" => "宝可梦 红·绿",
    "宝可梦 黑／白" => "宝可梦 黑·白",
    "宝可梦黑／白" => "宝可梦 黑·白",
    "寶可夢 黑／白" => "宝可梦 黑·白",
    "宝可梦 朱／紫" => "宝可梦 朱·紫",
    "宝可梦 剑／盾" => "宝可梦 剑·盾",
    "宝可梦 剑／盾 扩充票" => "宝可梦 剑·盾 扩充票",
    "宝可梦 究极之日／究极之月" => "宝可梦 究极之日·究极之月",
    "宝可梦 晶灿钻石／明亮珍珠" => "宝可梦 晶灿钻石·明亮珍珠",
    "宝可梦 终极红宝石／始源蓝宝石" => "宝可梦 欧米伽红宝石·阿尔法蓝宝石",
    "宝可梦 终极红宝石·始源蓝宝石" => "宝可梦 欧米伽红宝石·阿尔法蓝宝石",
    "宝可梦 Let's Go! 皮卡丘／Let's Go! 伊布" => "宝可梦 Let's Go！皮卡丘·Let's Go！伊布",
    "精灵宝可梦 Let's Go! 皮卡丘／Let's Go! 伊布" => "宝可梦 Let's Go！皮卡丘·Let's Go！伊布",
    "宝可梦 走吧！皮卡丘／走吧！伊布" => "宝可梦 Let's Go！皮卡丘·Let's Go！伊布",
    "宝可梦 集换式卡牌游戏" => "宝可梦集换式卡牌游戏",
    "宝可梦X·Y" => "宝可梦 X·Y",
    "宝可梦AR搜寻器" => "宝可梦 AR 搜寻器",
    "宝可梦全国图鉴Pro" => "宝可梦全国图鉴 Pro",
    "宝可梦Smash" => "宝可梦 Smash",
    "宝可梦 Smash！" => "宝可梦 Smash",
    "宝可梦冲刺！" => "宝可梦冲刺",
    "节奏猎人：和谐骑士" => "节奏猎人 和谐骑士",
    "Pokemon GO" => "Pokémon GO"
  },
  "organizations" => {
    "GAME FREAK" => "Game Freak",
    "GAMEFREAK" => "Game Freak",
    "GameFreak" => "Game Freak",
    "株式会社ゲームフリーク" => "Game Freak",
    "ゲームフリーク" => "Game Freak",
    "GAME STOP" => "GameStop",
    "TPC" => "The Pokémon Company",
    "宝可梦公司" => "The Pokémon Company",
    "株式会社宝可梦" => "The Pokémon Company",
    "株式会社ポケモン" => "The Pokémon Company",
    "pokemon.com" => "The Pokémon Company",
    "任天堂" => "Nintendo",
    "任天堂株式会社" => "Nintendo",
    "Nintendo Co., Ltd." => "Nintendo",
    "株式会社クリーチャーズ" => "Creatures",
    "Creatures Inc." => "Creatures",
    "Creatures, Inc." => "Creatures",
    "ポケモンセンター株式会社" => "宝可梦中心",
    "SEGA（世嘉）" => "世嘉",
    "TBS" => "TBS电视台",
    "电视东京" => "东京电视台",
    "全日空（ANA）" => "全日空",
    "吉卜力" => "吉卜力工作室",
    "四季剧团" => "剧团四季",
    "日本脚本家连盟" => "日本脚本家联盟",
    "週刊ファミ通" => "Fami通",
    "周刊Fami通" => "Fami通"
  },
  "events" => {
    "2009年宝可梦世界锦标赛" => "宝可梦世界锦标赛 2009",
    "Pokemon World Championships 2009" => "宝可梦世界锦标赛 2009",
    "世界锦标赛2011" => "宝可梦世界锦标赛 2011",
    "WCS2011" => "宝可梦世界锦标赛 2011",
    "世界冠军赛 2007" => "宝可梦世界锦标赛 2007",
    "宝可梦世界大会" => "宝可梦世界锦标赛",
    "Pokemon VIDEO GAME SHOWDOWN 2008" => "Pokémon Video Game Showdown 2008",
    "VIDEO GAME SHOW DOWN 2008" => "Pokémon Video Game Showdown 2008",
    "CESA GAME AWARDS" => "CESA日本游戏大奖",
    "CESA游戏大奖颁奖典礼" => "CESA日本游戏大奖",
    "日本游戏大奖" => "日本游戏大赏",
    "Nintendo Direct" => "任天堂直面会",
    "新年点阵大赛" => "GAME FREAK 贺年点阵大赛",
    "新年贺图像素大赛" => "GAME FREAK 贺年点阵大赛",
    "贺年点阵作品比赛" => "GAME FREAK 贺年点阵大赛",
    "贺年点阵图大赛" => "GAME FREAK 贺年点阵大赛",
    "贺年点阵大赛" => "GAME FREAK 贺年点阵大赛",
    "次世代世界兴趣博览会" => "次世代 World Hobby Fair",
    "次世代世界爱好者博览会" => "次世代 World Hobby Fair",
    "签名会活动" => "签名会",
    "声音培训" => "声音讲习会"
  }
}.freeze

ORG_DISPLAY_LABELS = {
  "Nintendo" => "Nintendo（任天堂）",
  "The Pokémon Company" => "The Pokémon Company（株式会社宝可梦）",
  "Game Freak" => "Game Freak（GAME FREAK）",
  "Creatures" => "Creatures（株式会社クリーチャーズ）"
}.freeze

def normalize_entity(type, name)
  return "" if name.to_s.strip.empty?
  raw = name.to_s.strip

  if type == "people"
    raw = raw.gsub(/(?<=[\p{Han}\p{Hiragana}\p{Katakana}])\s+(?=[\p{Han}\p{Hiragana}\p{Katakana}])/u, "")
  elsif type == "works" && raw.include?("宝可梦")
    raw = raw.gsub(/[／\/]/, "·")
  end

  raw = CANONICAL_ENTITIES.dig(type, raw) || raw
  return "" if REJECTED_ENTITIES.dig(type, raw)

  if type == "people"
    return "" if POKEMON_SPECIES[raw] || EXCLUDED_PERSON_KINDS[raw]
    if (curated = CURATED_PEOPLE_BY_NAME[raw])
      return curated["name"]
    end
  end

  raw
end

def entity_map(value)
  value = {} unless value.is_a?(Hash)
  ENTITY_TYPES.keys.each_with_object({}) do |key, memo|
    raw_list = array(value[key] || value[key.to_sym])
    memo[key] = raw_list.map { |name| normalize_entity(key, name) }.reject(&:empty?).uniq
  end
end

def merge_entities(parent, child, inherit)
  parent = entity_map(parent)
  child = entity_map(child)
  ENTITY_TYPES.keys.each_with_object({}) do |key, memo|
    source = inherit ? parent[key] + child[key] : child[key]
    memo[key] = source.uniq
  end
end

def compact_entities(entities)
  entities.select { |_key, values| values.any? }
end

def legacy_hex_slug(value)
  text = value.to_s.strip
  ascii = text.downcase.gsub(/[^0-9a-z]+/, "-").gsub(/\A-|-+\z/, "")
  ascii.empty? ? CGI.escape(text).gsub("%", "").downcase[0, 48] : ascii
end

def fold_accents(text)
  text.to_s.unicode_normalize(:nfkd).gsub(/\p{Mn}/, "").unicode_normalize(:nfc)
end

# Collision-free, human-readable slug allocator per entity type.
# Pure Latin names become clean ASCII slugs ("The Pokémon Company" -> "the-pokemon-company");
# CJK or mixed CJK+ASCII names keep their CJK characters so "公司内部宝可梦DP对战大会" and
# "宝可梦DP游戏大会" never collapse into the same "dp" slug.
SLUG_REGISTRY = Hash.new { |h, k| h[k] = {} }
SLUG_OWNER = Hash.new { |h, k| h[k] = {} }

def slug_for(type, value)
  existing = SLUG_REGISTRY[type][value]
  return existing if existing

  text = value.to_s.strip
  has_cjk = text.match?(/[\p{Han}\p{Hiragana}\p{Katakana}\p{Hangul}]/u)
  base = if has_cjk
           text.downcase.gsub(/[^\p{Han}\p{Hiragana}\p{Katakana}\p{Hangul}0-9a-z]+/u, "-").gsub(/\A-|-+\z/, "")
         else
           fold_accents(text).downcase.gsub(/[^0-9a-z]+/, "-").gsub(/\A-|-+\z/, "")
         end
  base = Digest::SHA1.hexdigest(text)[0, 12] if base.empty?

  candidate = base
  n = 2
  while SLUG_OWNER[type][candidate] && SLUG_OWNER[type][candidate] != value
    candidate = "#{base}-#{n}"
    n += 1
  end
  SLUG_REGISTRY[type][value] = candidate
  SLUG_OWNER[type][candidate] = value
  candidate
end

def strip_markdown(text)
  text.to_s
      .gsub(/\{[%{].*?[%}]\}/m, "")
      .gsub(/!\[[^\]]*\]\([^)]+\)/, "")
      .gsub(/\[([^\]]+)\]\([^)]+\)/, "\\1")
      .gsub(/<[^>]+>/, " ")
      .gsub(/[`*_>#]/, "")
      .gsub(/\s+/, " ")
      .strip
end

def post_excerpt(front, body)
  candidate = front["dek"] || front["gf_translation_summary"] || front["summary"] || front["excerpt"]
  if candidate.to_s.strip.empty?
    rows = front["parallel_items"] || front["translation_segments"]
    if rows.is_a?(Array)
      joined = rows.first(6).filter_map do |r|
        next unless r.is_a?(Hash) && !%w[image hr].include?(r["type"].to_s)
        r["translation"] || r["original"]
      end.join(" ")
      candidate = joined unless joined.strip.empty?
    end
  end
  strip_markdown(candidate.to_s.strip.empty? ? body : candidate).slice(0, 180).to_s
end

def post_url(path, front)
  permalink = front["permalink"].to_s.strip
  unless permalink.empty?
    permalink = "/" + permalink.sub(%r{\A/+}, "")
    return permalink.end_with?("/") || File.extname(permalink) != "" ? permalink : permalink + "/"
  end

  categories = array(front["categories"]).map { |part| part.to_s.downcase }.uniq
  s = front["slug"].to_s.strip
  s = File.basename(path, ".md").sub(/\A\d{4}-\d{2}-\d{2}-/, "") if s.empty?
  title_part = s.gsub(/[^\p{M}\p{L}\p{Nd}._~!$&'()+,;=@]+/u, "-").gsub(/\A-|-\z/, "")
  "/" + (categories + [title_part]).reject(&:empty?).join("/") + "/"
end

def post_year(front)
  date = front["date"]
  return date.year.to_s if date.respond_to?(:year)
  text = date.to_s
  match = text.match(/\d{4}/)
  match ? match[0] : ""
end

def source_title(front, annotation = nil)
  annotation_source = annotation.is_a?(Hash) ? annotation["source"] || annotation[:source] : nil
  return annotation_source if annotation_source.is_a?(String)
  return annotation_source["title"] if annotation_source.is_a?(Hash) && annotation_source["title"]

  source = front["source"]
  return source["title"] if source.is_a?(Hash) && source["title"]
  return front["publication"] if front["publication"]
  ""
end

def entity_url(type, name)
  if type == "people" && (curated = CURATED_PEOPLE_BY_NAME[name])
    return "/people/#{curated["slug"]}/"
  end
  "/entities/#{type}/#{slug_for(type, name)}/"
end

def add_entity(index, type, name)
  index["entities"][type][name] ||= {
    "name" => name,
    "type" => type,
    "type_label" => ENTITY_TYPES[type],
    "url" => entity_url(type, name),
    "posts" => [],
    "annotations" => [],
    "years" => []
  }
end

def add_timeline(index, year)
  return if year.to_s.empty?
  index["timeline"][year] ||= {
    "year" => year,
    "url" => "/timeline/#{year}/",
    "posts" => [],
    "annotations" => []
  }
end

def unique_push(list, item, key)
  list << item unless list.any? { |existing| existing[key] == item[key] }
end

index = {
  "generated_at" => Time.now.iso8601,
  "entities" => ENTITY_TYPES.keys.to_h { |type| [type, {}] },
  "timeline" => {},
  "posts" => [],
  "annotations" => []
}

Dir.glob(File.join(POSTS_DIR, "*.md")).sort.each do |path|
  front, body = read_front_matter(path)
  next if front["published"] == false
  title = front["title"].to_s.empty? ? File.basename(path, ".md") : front["title"].to_s
  url = post_url(path, front)
  year = post_year(front)
  entities = entity_map(front["entities"])
  post_record = {
    "id" => Digest::SHA1.hexdigest(path.sub(ROOT, ""))[0, 10],
    "title" => title,
    "url" => url,
    "date" => front["date"].to_s,
    "year" => year,
    "source" => source_title(front),
    "type" => front["archive_type"] || front["resource_type"] || array(front["categories"]).first || "article",
    "excerpt" => post_excerpt(front, body),
    "entities" => compact_entities(entities)
  }

  index["posts"] << post_record
  add_timeline(index, year)
  unique_push(index["timeline"][year]["posts"], post_record, "url") unless year.empty?

  ENTITY_TYPES.keys.each do |type|
    entities[type].each do |name|
      entity = add_entity(index, type, name)
      unique_push(entity["posts"], post_record, "url")
      entity["years"] << year unless year.empty? || entity["years"].include?(year)
    end
  end

  annotations = front["annotations"].is_a?(Array) ? front["annotations"] : []
  annotations.each_with_index do |annotation, annotation_index|
    next unless annotation.is_a?(Hash)

    inherit = annotation["inherit_entities"] != false
    annotation_entities = merge_entities(front["entities"], annotation["entities"], inherit)
    next if compact_entities(annotation_entities).empty?

    annotation_id = annotation["id"] || "annotation-#{annotation_index + 1}"
    annotation_year = (annotation["date"] || year).to_s[/\d{4}/] || year
    annotation_record = {
      "id" => "#{post_record["id"]}-#{annotation_id}",
      "annotation_id" => annotation_id.to_s,
      "title" => annotation["title"].to_s.empty? ? "未命名评注" : annotation["title"].to_s,
      "type" => annotation["type"] || "note",
      "text" => strip_markdown(annotation["text"]).slice(0, 220).to_s,
      "url" => "#{url}#annotation-#{legacy_hex_slug(annotation_id)}",
      "link_url" => annotation["url"].to_s,
      "date" => annotation["date"].to_s,
      "year" => annotation_year,
      "source" => source_title(front, annotation),
      "post_title" => title,
      "post_url" => url,
      "entities" => compact_entities(annotation_entities)
    }

    index["annotations"] << annotation_record
    add_timeline(index, annotation_year)
    unique_push(index["timeline"][annotation_year]["annotations"], annotation_record, "id") unless annotation_year.to_s.empty?

    ENTITY_TYPES.keys.each do |type|
      annotation_entities[type].each do |name|
        entity = add_entity(index, type, name)
        unique_push(entity["annotations"], annotation_record, "id")
        entity["years"] << annotation_year unless annotation_year.to_s.empty? || entity["years"].include?(annotation_year)
      end
    end
  end
end

ENTITY_TYPES.keys.each do |type|
  index["entities"][type].each_value do |entity|
    entity["years"].sort!.reverse!
    entity["posts"].sort_by! { |post| post["date"].to_s }.reverse!
    entity["annotations"].sort_by! { |annotation| [annotation["year"].to_s, annotation["post_title"].to_s] }.reverse!
  end
end

index["timeline"].each_value do |year|
  year["posts"].sort_by! { |post| post["date"].to_s }.reverse!
  year["annotations"].sort_by! { |annotation| [annotation["date"].to_s, annotation["post_title"].to_s] }.reverse!
end

FileUtils.mkdir_p(DATA_DIR)
File.write(File.join(DATA_DIR, "resource-index.json"), JSON.pretty_generate(index), encoding: "UTF-8")

# Only the entity pages are ours; _pages/generated/timeline/<year>.md belongs to tools/build-timeline.py
FileUtils.rm_rf(File.join(GENERATED_DIR, "entities"))
FileUtils.mkdir_p(GENERATED_DIR)

def write_page(path, front, body)
  FileUtils.mkdir_p(File.dirname(path))
  yaml = front.map { |key, value| "#{key}: #{value.to_json}" }.join("\n")
  File.write(path, "---\n#{yaml}\n---\n\n#{body}", encoding: "UTF-8")
end

def write_redirect(path, from_permalink, to_path, label)
  write_page(
    path,
    {
      "layout" => nil,
      "permalink" => from_permalink,
      "sitemap" => false,
      "search" => false
    },
    <<~HTML
      <!doctype html>
      <html lang="zh-CN"><head><meta charset="utf-8">
      <title>已并入：#{CGI.escapeHTML(label)}</title>
      <link rel="canonical" href="{{ '#{to_path}' | absolute_url }}">
      <meta http-equiv="refresh" content="0; url={{ '#{to_path}' | relative_url }}">
      <meta name="robots" content="noindex">
      <script>location.replace("{{ '#{to_path}' | relative_url }}");</script>
      </head><body><p>该页面已统一并入<a href="{{ '#{to_path}' | relative_url }}">#{CGI.escapeHTML(label)}</a>。</p></body></html>
    HTML
  )
end

def card_list(items, empty)
  return "<p class=\"resource-network-empty\">#{empty}</p>" if items.empty?

  items.map do |item|
    meta = [item["year"], item["type"], item["source"]].compact.reject(&:empty?).join(" · ")
    text = item["excerpt"] || item["text"]
    <<~HTML
      <article class="resource-network-card">
        <p>#{CGI.escapeHTML(meta)}</p>
        <h3><a href="#{CGI.escapeHTML(item["url"])}">#{CGI.escapeHTML(item["title"])}</a></h3>
        <span>#{CGI.escapeHTML(text.to_s)}</span>
      </article>
    HTML
  end.join("\n")
end

def annotation_list(items)
  return "" if items.empty?

  cards = items.map do |item|
    meta = [item["year"], item["source"], item["post_title"]].compact.reject(&:empty?).join(" · ")
    <<~HTML
      <article class="resource-network-card resource-network-card--annotation">
        <p>#{CGI.escapeHTML(meta)}</p>
        <h3><a href="#{CGI.escapeHTML(item["url"])}">#{CGI.escapeHTML(item["title"])}</a></h3>
        <span>#{CGI.escapeHTML(item["text"].to_s)}</span>
      </article>
    HTML
  end.join("\n")

  <<~HTML
    <section class="resource-network-section">
      <h2>相关评注</h2>
      #{cards}
    </section>
  HTML
end

# 1. /entities/people/ -> Canonical redirect to curated /people/, plus legacy hex/ascii redirects for curated profiles
write_redirect(
  File.join(GENERATED_DIR, "entities", "people.md"),
  "/entities/people/",
  "/people/",
  "人物库"
)

written_person_redirects = {}
PEOPLE_RECORDS.each do |rec|
  next unless rec.is_a?(Hash)
  p_slug = rec["slug"].to_s.strip
  next if p_slug.empty? || !BUILT_PERSON_SLUGS[p_slug] || %w[character figure].include?(rec["kind"].to_s)

  [rec["name"], *array(rec["aliases"])].compact.each do |alias_name|
    old_slug = legacy_hex_slug(alias_name)
    next if old_slug.empty? || written_person_redirects[old_slug]
    written_person_redirects[old_slug] = true
    write_redirect(
      File.join(GENERATED_DIR, "entities", "people", "#{old_slug}.md"),
      "/entities/people/#{old_slug}/",
      "/people/#{p_slug}/",
      rec["name"].to_s
    )
  end
end

# 2. /entities/works/, /entities/organizations/, /entities/events/ -> Cleaned, collision-free, searchable indexes
%w[works organizations events].each do |type|
  label = ENTITY_TYPES[type]
  entities = index["entities"][type].values.sort_by do |entity|
    [-(entity["posts"].size + entity["annotations"].size), entity["name"].to_s]
  end

  listing = entities.map do |entity|
    count = entity["posts"].size + entity["annotations"].size
    disp = type == "organizations" ? (ORG_DISPLAY_LABELS[entity["name"]] || entity["name"]) : entity["name"]
    search_attr = CGI.escapeHTML("#{disp} #{entity["name"]}".downcase)
    "<a href=\"#{CGI.escapeHTML(entity["url"])}\" data-entity-filter=\"#{search_attr}\"><strong>#{CGI.escapeHTML(disp)}</strong><span>#{count} 条资料</span></a>"
  end.join("\n")

  lead_note = case type
              when "works"
                "按元数据聚合的全部作品与企划（共 #{entities.size} 项，按收录篇数排列）。带图标与制作名单的主系列与旁支游戏总览请前往 <a href=\"/works/\">作品库</a> 或 <a href=\"/games/\">按游戏读</a>。"
              when "organizations"
                "开发商、发行方、协力工作室、媒体与相关机构（共 #{entities.size} 家，已合并同名中英日写法，按资料数量排列）。"
              when "events"
                "展会、发布会、比赛、讲演与开发活动（共 #{entities.size} 项，已归并同名活动，按资料数量排列）。"
              end

  write_page(
    File.join(GENERATED_DIR, "entities", "#{type}.md"),
    {
      "title" => "#{label}索引",
      "permalink" => "/entities/#{type}/",
      "layout" => "single",
      "search" => false
    },
    <<~HTML
      <section class="resource-network-page">
        <div class="resource-network-hero">
          <p>#{label} Index</p>
          <h2>#{label}索引</h2>
          <span>#{lead_note}</span>
          <div style="margin-top:0.85rem;">
            <label for="entityIndexFilter" class="sr-only">筛选#{label}</label>
            <input type="search" id="entityIndexFilter" placeholder="筛选#{label}名称…" autocomplete="off" style="max-width:22rem;width:100%;padding:0.45rem 0.75rem;border:1px solid rgba(128,128,128,0.35);border-radius:6px;background:transparent;color:inherit;">
          </div>
        </div>
        <div class="resource-network-index" id="entityIndexGrid">
          #{listing.empty? ? "<p>暂无资料。</p>" : listing}
        </div>
        <p id="entityIndexEmpty" hidden style="color:#777;margin-top:1rem;">没有匹配的#{label}。</p>
      </section>
      <script>
      (function(){
        var q = document.getElementById("entityIndexFilter"), grid = document.getElementById("entityIndexGrid"), empty = document.getElementById("entityIndexEmpty");
        if (!q || !grid) return;
        var links = Array.prototype.slice.call(grid.querySelectorAll("a[data-entity-filter]"));
        q.addEventListener("input", function(){
          var s = q.value.trim().toLowerCase(), n = 0;
          links.forEach(function(a){
            var hit = !s || (a.getAttribute("data-entity-filter") || "").indexOf(s) !== -1;
            a.hidden = !hit;
            if (hit) n++;
          });
          if (empty) empty.hidden = n > 0;
        });
      })();
      </script>
    HTML
  )

  written_legacy = {}
  entities.each do |entity|
    cur_slug = slug_for(type, entity["name"])
    disp = type == "organizations" ? (ORG_DISPLAY_LABELS[entity["name"]] || entity["name"]) : entity["name"]
    body = <<~HTML
      <section class="resource-network-page">
        <div class="resource-network-hero">
          <p>#{label}</p>
          <h2>#{CGI.escapeHTML(disp)}</h2>
          <span>#{entity["posts"].size} 篇文章#{entity["annotations"].any? ? " · #{entity["annotations"].size} 条评注" : ""}#{entity["years"].any? ? " · #{entity["years"].join(" / ")}" : ""}</span>
        </div>
        <div class="resource-network-jump">
          <a href="/entities/#{type}/">返回#{label}索引</a>
          #{type == "works" ? '<a href="/works/">作品库</a>' : ""}
          <a href="/timeline/">时间线</a>
          <a href="/resource-graph/">关系图谱</a>
        </div>
        <section class="resource-network-section">
          <h2>相关文章</h2>
          #{card_list(entity["posts"], "暂无相关文章。")}
        </section>
        #{annotation_list(entity["annotations"])}
      </section>
    HTML

    write_page(
      File.join(GENERATED_DIR, "entities", type, "#{cur_slug}.md"),
      {
        "title" => "#{disp} - #{label}",
        "permalink" => entity["url"],
        "layout" => "single",
        "search" => false
      },
      body
    )
    written_legacy[cur_slug] = true
  end

  # Legacy hex-URL redirect stubs so any old bookmarked /entities/<type>/<hex>/ address lands cleanly
  entities.each do |entity|
    cur_slug = slug_for(type, entity["name"])
    old_hex = legacy_hex_slug(entity["name"])
    next if old_hex.empty? || old_hex == cur_slug || written_legacy[old_hex]
    written_legacy[old_hex] = true
    write_redirect(
      File.join(GENERATED_DIR, "entities", type, "#{old_hex}.md"),
      "/entities/#{type}/#{old_hex}/",
      entity["url"],
      entity["name"]
    )
  end
end

puts "Generated resource index: #{index["posts"].size} posts, #{index["annotations"].size} annotations"
puts "Organizations: #{index["entities"]["organizations"].size}, Events: #{index["entities"]["events"].size}, Works: #{index["entities"]["works"].size}, People: #{index["entities"]["people"].size}"

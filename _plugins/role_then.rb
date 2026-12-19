# frozen_string_literal: true

require 'cgi'

module PokeAmice
  # What somebody was when an entry was published, for the quote card (_includes/cite-data.html).
  # people.yml's `org` and `role` sum up a career, so they cannot stand beside an old quotation.
  # In order:
  #   1. the entry's own words: its `cast`, or the brackets after the name in `interviewee`
  #      (cite.js reads the latter itself);
  #   2. a company title stated by the library's own texts for that month (_data/people_titles.yml);
  #   3. the credit on the game the entry is about, or else on a game of the three years before,
  #      the main series first - written with the game's name, since it is a credit and not a post
  #      in a company. Somebody thanked on the entry's own game is not given another game's credit.
  # Nothing is guessed: with none of these the card shows the name alone.
  module RoleThen
    # A credit worth a line, best first. Anything else (thanks, coordination, debugging, a credit
    # left half in English) is not shown.
    RANK = [
      [/\A(总监|游戏总监|指导|总监\/软件工程)\z/, '总监'],
      [/\A(制作人|制作|游戏制作人)\z/, '制作人'],
      [/\A执行制作人\z/, '执行制作人'],
      [/\A总制作人\z/, '总制作人'],
      [/\A副总监\z/, '副总监'],
      [/\A(企划|美术|2D 美术|3D 美术|图形|音乐|声音|音响|战斗|角色美术|程序|技术|剧本|艺术|关卡|世界观|CG )总监\z/, nil],
      [/\A(主程序员?|首席程序员?|程序组长|企划组长|美术组长)\z/, nil],
      [/\A宝可梦角色设计\z/, '宝可梦设计'],
      [/\A(怪兽设计|宝可梦设计|宝可梦设计与图形设计)\z/, '宝可梦设计'],
      [/\A(角色设计|游戏设计|地图设计|对战设计|系统设计|界面设计)\z/, nil],
      [/\A(All-Round 游戏设计)\z/, '游戏设计'],
      [/\A(游戏地图设计)\z/, '地图设计'],
      [/\A(对战系统设计|游戏对战系统设计)\z/, '对战系统设计'],
      [/参数设计\z/, '参数设计'],
      [/\A(游戏对白设计)\z/, '对白设计'],
      [/\A(监修)\z/, nil],
      [/\A(剧情剧本|游戏剧本|剧本|世界观与剧情|概念与剧情)\z/, '剧本'],
      [/\A(音乐|音乐作曲|作曲)\z/, '作曲'],
      [/\A(游戏企划|企划)\z/, '企划'],
      [/\A(程序|程序员|系统程序|软件开发工程)\z/, '程序'],
      [/\A(对战程序|对战系统程序)\z/, '对战程序'],
      [/\A(技术美术)\z/, nil],
      [/\A(宝可梦角色建模|宝可梦 3D 建模)\z/, '宝可梦建模'],
      [/\A(3D 地图图形)\z/, '地图美术'],
      [/\A(音效|声音设计)\z/, nil],
      [/\A(插画|美术|图形|图形设计)\z/, nil]
    ].freeze
    CRAFT = RANK.index { |pattern, _| pattern.match?('宝可梦角色设计') }
    RANK_JA = {
      '总监' => 'ディレクター', '制作人' => 'プロデューサー', '执行制作人' => 'エグゼクティブプロデューサー',
      '总制作人' => 'ゼネラルプロデューサー', '副总监' => 'サブディレクター', '宝可梦设计' => 'ポケモンデザイン',
      '角色设计' => 'キャラクターデザイン', '游戏设计' => 'ゲームデザイン', '剧本' => 'シナリオ', '作曲' => '音楽',
      '企划' => 'プランニング', '程序' => 'プログラム', '音效' => 'サウンドエフェクト', '美术总监' => 'アートディレクター',
      '企划总监' => 'プランニングディレクター', '图形总监' => 'グラフィックディレクター'
    }.freeze
    # for a quotation of an English original (cite.js sets the speaker's name and post in the language quoted)
    RANK_EN = {
      '总监' => 'Director', '制作人' => 'Producer', '执行制作人' => 'Executive Producer',
      '总制作人' => 'General Producer', '副总监' => 'Sub Director', '宝可梦设计' => 'Pokémon Design',
      '角色设计' => 'Character Design', '游戏设计' => 'Game Design', '剧本' => 'Scenario', '作曲' => 'Music',
      '企划' => 'Planning', '程序' => 'Programming', '音效' => 'Sound Effects', '美术总监' => 'Art Director',
      '企划总监' => 'Planning Director', '图形总监' => 'Graphics Director', '地图设计' => 'Map Design',
      '对战设计' => 'Battle Design', '系统设计' => 'System Design', '界面设计' => 'UI Design'
    }.freeze

    class << self
      def text(data, name, post, lang = 'zh')
        person = record(data, name)
        own = Array(post['cast']).find { |c| c.is_a?(Hash) && c['name'] == name && c['role'].to_s != '' }
        return own['role'] if own && lang == 'zh'
        return '' unless person && post['date']

        title(data, person, post['date'], lang) || credit(data, person, post, lang) || ''
      end

      private

      def record(data, name)
        slug = (data['person_identity_aliases'] || {})[name]
        people = Array(data['people'])
        people.find { |p| p['slug'] == slug } || people.find { |p| p['name'] == name || Array(p['aliases']).include?(name) }
      end

      def title(data, person, date, lang)
        month = date.strftime('%Y-%m')
        row = Array((data['people_titles'] || {})[person['slug']]).find { |r| r['from'].to_s <= month && (r['to'].nil? || month <= r['to'].to_s) }
        row && row[lang]
      end

      def credit(data, person, post, lang)
        rows = Array(((data['credits_people'] || {})[person['slug']] || {})['credits'])
        return nil if rows.empty?

        games = Array(data['credits_games']).to_h { |g| [g['slug'], g] }
        works = Array((post['entities'] || {})['works'])
        year = post['date'].year
        own = games.values.select { |g| works.include?(g['work']) && (g['year'].to_i - year).abs <= 2 }.map { |g| g['slug'] }
        on_own = rows.any? { |r| own.include?(r['game']) }
        ranked = rows.group_by { |r| r['game'] }.filter_map do |slug, list|
          game = games[slug]
          roles = game && list.filter_map { |r| rank(r['role_zh']) }.uniq { |r| r[1] }.sort_by(&:first)
          next if roles.nil? || roles.empty?

          gap = list.first['year'].to_i - year
          about = own.include?(slug)
          # credits are dated by year only, so a game of the same year may not have been out yet
          next unless about || (!on_own && gap.between?(-3, -1))

          [[about ? 0 : 1, about || game['core'] ? 0 : 1, gap.abs, game['core'] ? 0 : 1, roles.first.first], game, roles]
        end
        best = ranked.min_by(&:first)
        best && write(best[1], best[2], lang)
      end

      def rank(zh)
        clean = zh.to_s.split(' / ').last.to_s.split('--').first.to_s.gsub(/([23])-D/, '\1D').strip
        RANK.each_with_index { |(pattern, short), i| return [i, short || clean] if clean.match?(pattern) }
        nil
      end

      # one leading credit, and a craft beside it when the same person did one: 总监·宝可梦设计
      def write(game, roles, lang)
        lead = roles.first
        craft = roles.find { |r| r[0] >= CRAFT && !lead[1].include?(r[1]) && !r[1].include?(lead[1]) }
        names = [lead, craft].compact.map { |r| r[1] }
        if lang == 'ja'
          names = names.filter_map { |n| RANK_JA[n] }
          title = CGI.unescape(game['source_ja'].to_s.split('/wiki/').last.to_s).tr('_', ' ').sub(/のスタッフクレジット\z/, '')
          return nil if names.empty? || title.empty?

          return "『#{title}』#{names.join('・')}"
        end
        if lang == 'en'
          names = names.filter_map { |n| RANK_EN[n] }
          title = game['title'].to_s.sub(/\s*\(JP\)\z/, '')
          return nil if names.empty? || title.empty?

          return "#{names.join(' / ')}, #{title}"
        end
        "《#{game['work'] || game['title_zh']}》#{names.join('·')}"
      end
    end
  end

  module RoleThenFilters
    def role_then(name, post, lang = 'zh')
      code = lang.to_s
      RoleThen.text(@context.registers[:site].data, name.to_s, post, code.start_with?('ja') ? 'ja' : code.start_with?('en') ? 'en' : 'zh')
    end
  end
end

Liquid::Template.register_filter(PokeAmice::RoleThenFilters) if defined?(Liquid::Template)

# frozen_string_literal: true

require 'cgi'
require 'uri'
require_relative 'english_discovery'

module PokeAmice
  # Fills site.data.lang_home.en / .ja for the two home pages (_layouts/language-home.html): the entries that
  # can be read in that language, in the order the page shows them, and what the filter bar counts. Words, outlet
  # names and the few titles the posts lack are in _data/language_home.yml.
  #   en  English originals, published English translations, and posts with an `english:` block
  #   ja  the _ja collection (tools/build-ja-edition.py)
  class LanguageHome
    CJK = /[\p{Han}\p{Hiragana}\p{Katakana}]/
    ENGLISH = %w[en en-us en-gb english 英语 英文].freeze

    def initialize(site)
      @site = site
      @config = site.data['language_home']
      @identities = site.data['person_identities'] || {}
      @aliases = site.data['person_identity_aliases'] || {}
      @records = site.data['person_records'] || {}
      @works = site.data['works_by_name'] || {}
      @games = {}
      Array(site.data['credits_games']).each { |game| [game['work'], game['title_zh']].compact.each { |name| @games[name] ||= game } }
      @posts = site.posts.docs.to_h { |post| [stem(post), post] }
      @ja = (site.collections['ja'] ? site.collections['ja'].docs : [])
      @ja_by_stem = @ja.to_h { |doc| [doc.data['zh_stem'].to_s, doc] }
    end

    def apply
      en = english
      @site.data['lang_home'] = { 'en' => summary(en, 'en'), 'ja' => summary(japanese, 'ja') }
      english_page = @site.pages.find { |page| page.url == '/en/' }
      english_page.data['discovery_schema'] = EnglishDiscovery.new(@site).schema(english_page) if english_page
    end

    private

    def stem(doc)
      File.basename(doc.path, File.extname(doc.path))
    end

    # ---- entries -------------------------------------------------------------------------------------------

    def english
      skip = Array(@config['skip_en'])
      translated = Array(@config['translated'])
      @posts.filter_map do |name, post|
        data = post.data
        next if data['search'] == false || skip.include?(name)

        block = data['english'].is_a?(Hash) ? data['english'] : nil
        next unless block || (language(data) && data['inv_kind'] == 'interview')

        outlet = english_outlet(name, data)
        people = people_of((data['entities'] || {})['people'], 'name_en')
        title = block ? block['title'] : english_title(name, data, outlet, people)
        kind = block ? 'ai' : translated.include?(name) ? 'tr' : 'en'
        row(post, 'en').merge(
          'url' => "#{post.url}?#{block ? 'lang=en' : 'view=original'}", 'title' => title, 'outlet' => outlet,
          'people' => people, 'text' => kind, 'note' => @config['en']['texts'][kind], 'state' => @config['en']['states'][kind],
          'dek' => block ? block['dek'].to_s : opening(data), 'original_title' => kind == 'en' ? '' : native_title(data, title)
        )
      end
    end

    def japanese
      @ja.filter_map do |doc|
        data = doc.data
        post = @posts[data['zh_stem'].to_s]
        next unless post

        lang = data['original_lang_name'].to_s
        source = data['source'].is_a?(Hash) ? data['source'] : {}
        row(post, 'ja').merge(
          'url' => doc.url, 'title' => (data['display_title'] || data['title']).to_s, 'outlet' => data['source_name'].to_s,
          'people' => people_of(data['people_ja'], nil), 'text' => lang, 'note' => "#{lang}から", 'state' => @config['ja']['state'],
          'dek' => (data['dek'] || data['description']).to_s, 'original_title' => source['title'].to_s,
          'host' => host_of(source['url'] || data['original_link'])
        )
      end
    end

    def row(post, lang)
      { 'post' => post, 'date' => post.date.strftime('%Y-%m-%d'), 'year' => post.date.year,
        'works' => works_of((post.data['entities'] || {})['works'], lang) }
    end

    def language(data)
      source = data['source'].is_a?(Hash) ? data['source'] : {}
      ENGLISH.include?((data['original_lang'] || data['original_language'] || source['language'] || data['source_language']).to_s.downcase)
    end

    def english_outlet(name, data)
      given = (@config['outlets'] || {})[name]
      return given if given

      ja = @ja_by_stem[name]
      return ja.data['source_name'].to_s if ja

      source = data['source'].is_a?(Hash) ? data['source'] : {}
      outlet = (data['publication'] || source['publication'] || source['title']).to_s.split(/[（(]/).first.to_s.strip
      return outlet unless outlet.empty? || outlet.match?(CJK)

      Jekyll.logger.warn 'Language home:', "no English outlet name for #{name} (_data/language_home.yml, outlets)"
      ''
    end

    def english_title(name, data, outlet, people)
      title = (@config['titles'] || {})[name] || data['original_title'].to_s
      title = CGI.unescapeHTML(title.gsub(/<[^>]+>/, '')).strip
      return title unless title.empty? || title.match?(CJK)

      [outlet, people.first(3).map { |person| person['name'] }.join(', ')].reject(&:empty?).join(': ')
    end

    def native_title(data, title)
      original = data['original_title'].to_s
      original == title ? '' : original
    end

    # The first lines of the English text: what the quick look shows for an original, which has no English summary.
    def opening(data)
      rows = Array(data['parallel_items'] || data['translation_segments'])
      line = rows.find { |item| item.is_a?(Hash) && !%w[image heading].include?(item['type'].to_s) && item['original'].to_s.length > 60 }
      text = line ? line['original'].to_s.gsub(/<[^>]+>|\*+/, '').gsub(/\[([^\]]+)\]\([^)]*\)/, '\1').gsub(/\s+/, ' ').strip : ''
      text.length > 200 ? "#{text[0, 200].sub(/\s+\S*\z/, '')}…" : text
    end

    def host_of(url)
      text = url.to_s
      text = Regexp.last_match(1) if text =~ %r{web\.archive\.org/web/\d+[a-z_]*/(https?://.+)}i
      URI.parse(text).host.to_s.sub(/\Awww\./, '')
    rescue URI::InvalidURIError
      ''
    end

    # ---- names ---------------------------------------------------------------------------------------------

    # Registered people only; with `field` (name_en) those who have that name, else the name as the page gives it.
    def people_of(names, field)
      Array(names).filter_map do |name|
        slug = @aliases[name.to_s]
        identity = slug && @identities[slug]
        shown = field ? identity && identity[field] : name.to_s
        next if shown.to_s.empty?

        { 'name' => shown, 'key' => slug || shown, 'url' => identity && identity['url'], 'avatar' => slug && (@records[slug] || {})['avatar'],
          'aliases' => identity ? identity['aliases'].join(' ') : '' }
      end.uniq { |person| person['key'] }
    end

    def works_of(names, lang)
      Array(names).filter_map do |name|
        work = @works[name.to_s.strip]
        next unless work && work['icon']

        title = work_title(work['name'], lang)
        next Jekyll.logger.warn('Language home:', "no #{lang} name for #{work['name']} (_data/language_home.yml, works)") && nil unless title

        { 'title' => title, 'short' => title.sub(/\APokémon:? (?!GO\b|HOME\b|Bank\b|the\b)(?=\S)/, ''), 'icon' => work['icon'], 'icon2' => work['icon2'], 'zh' => work['name'] }
      end.uniq { |work| work['title'] }
    end

    # English from the staff roll's title, Japanese from the address of the Japanese page the roll was read from.
    def work_title(name, lang)
      given = ((@config['works'] || {})[name] || {})[lang]
      game = @games[name]
      return given if given
      return unless game
      return game['title'] if lang == 'en'

      page = URI.decode_www_form_component(game['source_ja'].to_s)[%r{/wiki/(.+?)のスタッフクレジット}, 1]
      page ? page.tr('_', ' ').sub(/\Aポケットモンスター ?/, '') : game['title']
    end

    # ---- the page ------------------------------------------------------------------------------------------

    def summary(rows, lang)
      rows = order(rows)
      years = rows.map { |r| r['year'] }.tally
      top = years.values.max || 1
      outlets = tally(rows.map { |r| r['outlet'] }.reject(&:empty?))
      span = years.empty? ? [] : (years.keys.min..years.keys.max).to_a
      {
        'entries' => rows, 'count' => rows.size, 'first_year' => span.first, 'last_year' => span.last,
        'outlets' => outlets.map { |name, n| { 'name' => name, 'count' => n, 'host' => rows.find { |r| r['outlet'] == name }['host'] } },
        'texts' => tally(rows.map { |r| r['text'] }).map { |key, n| { 'key' => key, 'count' => n, 'label' => lang == 'en' ? @config['en']['texts'][key] : key } },
        'years' => span.map { |year| { 'year' => year, 'count' => years[year].to_i, 'pct' => (years[year].to_i * 100.0 / top).round } },
        'people' => named(rows, 'people', 'key'), 'works' => named(rows, 'works', 'title'),
        'eras' => eras(rows), 'newest' => rows.map { |r| r['date'] }.max,
        'feature' => feature(rows, lang), 'door' => door(rows, outlets)
      }
    end

    # New translations first, then newest first; no outlet twice in a row while another is waiting.
    def order(rows)
      waiting = rows.sort_by { |r| [r['text'] == 'ai' ? 1 : 0, r['date'], r['url']] }.reverse
      out = []
      until waiting.empty?
        i = waiting.index { |r| out.empty? || r['text'] == 'ai' || r['outlet'] != out.last['outlet'] } || 0
        out << waiting.delete_at(i)
      end
      out
    end

    def tally(values)
      values.tally.sort_by.with_index { |(_, n), i| [-n, i] }
    end

    def named(rows, field, key)
      found = {}
      counts = Hash.new(0)
      rows.each { |r| r[field].each { |item| found[item[key]] ||= item; counts[item[key]] += 1 } }
      tally_order = found.keys.each_with_index.sort_by { |k, i| [-counts[k], i] }.map(&:first)
      tally_order.map { |k| found[k].merge('count' => counts[k]) }
    end

    # the shelves of the Chinese interview index (_includes/home-interview-index.html), by the same years
    def eras(rows)
      EnglishDiscovery::ERAS.filter_map do |era|
        items = rows.select { |r| (era['from']..era['to']).cover?(r['year']) }.sort_by { |r| [r['date'], r['url']] }
        { 'key' => era['key'], 'range' => era['range'], 'entries' => items, 'count' => items.size } unless items.empty?
      end
    end

    # the long card: the named set of translations when the site has one of them, else the first entry
    def feature(rows, lang)
      set = @config[lang]['feature'] || {}
      wanted = Array(set['stems']).filter_map { |name| rows.find { |r| r['text'] == 'ai' && stem(r['post']) == name } }
      return { 'entry' => rows.first } if wanted.empty?

      { 'entry' => wanted.first, 'title' => set['title'], 'text' => set['text'] }
    end

    # the second card: what was first printed elsewhere, and by whom
    def door(rows, outlets)
      printed = rows.reject { |r| %w[ai tr].include?(r['text']) }
      { 'n' => printed.size, 'first' => printed.map { |r| r['year'] }.min, 'last' => printed.map { |r| r['year'] }.max,
        'langs' => printed.map { |r| r['text'] }.uniq.size, 'outlet_count' => outlets.size,
        'outlets' => tally(printed.map { |r| r['outlet'] }.reject(&:empty?)).first(4).map(&:first) }
    end
  end
end

class LanguageHomeGenerator < Jekyll::Generator
  priority :low
  def generate(site)
    PokeAmice::LanguageHome.new(site).apply if site.data['language_home']
  end
end

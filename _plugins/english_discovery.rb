# frozen_string_literal: true

require 'json'
require_relative 'search_metadata'

module PokeAmice
  class EnglishDiscovery
    # The interview pages' era skins (_includes/era-skin.html draws the same lines): the English shelf
    # groups by them so each era can wear its own page template's look (assets/css/english-discovery.css).
    ERAS = [
      { 'key' => '1999', 'from' => 0, 'to' => 2001, 'range' => '1996–2001', 'name' => 'Early web' },
      { 'key' => '2003', 'from' => 2002, 'to' => 2005, 'range' => '2002–2005', 'name' => 'Portal years' },
      { 'key' => '2007', 'from' => 2006, 'to' => 2009, 'range' => '2006–2009', 'name' => 'DS web' },
      { 'key' => '2011', 'from' => 2010, 'to' => 2012, 'range' => '2010–2012', 'name' => 'Connected web' },
      { 'key' => '2014', 'from' => 2013, 'to' => 2016, 'range' => '2013–2016', 'name' => 'Editorial web' },
      { 'key' => '2019', 'from' => 2017, 'to' => 2021, 'range' => '2017–2021', 'name' => 'Switch era' },
      { 'key' => '2026', 'from' => 2022, 'to' => 9999, 'range' => '2022–2026', 'name' => 'Modern archive' }
    ].freeze

    def initialize(site)
      @site = site
      @config = site.data['english_discovery'] || {}
      @lang_home = site.data['language_home'] || {}
      @identities = site.data['person_identities'] || {}
      @metadata = SearchMetadata.new(site)
      @games = Array(site.data['credits_games'])
    end

    def apply
      interviews = @site.posts.docs.select { |post| SearchMetadata.interview?(post.data) }
      rows = interviews.map { |post| interview_row(post) }
      # The counts are the site inventory's (tools/site_inventory.py, _plugins/site_inventory.rb): an era
      # counts every inventory interview of those years, so the eras add up to the number the Chinese
      # home page prints; the records shown are still sampled from the named interviews above.
      metrics = (@site.data['site_inventory'] || {})['metrics'] || {}
      counted = @site.posts.docs.select { |post| post.data['inv_kind'] == 'interview' && post.data['inv_listed'] }
      eras = ERAS.map do |era|
        group = rows.select { |row| (era['from']..era['to']).cover?(row['year'].to_i) }
        era.merge('count' => counted.count { |post| (era['from']..era['to']).cover?(post.date.year) },
                  'items' => group.sort_by { |row| [row['original_en'] ? 0 : 1, row['year'], row['url']] }.first(4))
      end.reject { |era| era['count'].zero? }
      people = @identities.values.map do |identity|
        record = @site.data['people'].find { |person| person['slug'] == identity['slug'] }
        credit = (@site.data['credits_people'] || {})[identity['slug']] || {}
        identity.merge('avatar' => record['avatar'],
                       'interviews' => rows.count { |row| row['people'].any? { |person| person['slug'] == identity['slug'] } },
                       'credited_games' => Array(credit['credits']).map { |row| row['game'] }.compact.uniq.size.nonzero? || credit['games'].to_i,
                       'roles' => @metadata.roles_for_credits(credit).first(3))
      end
      games = @games.map do |game|
        path = @site.in_source_dir("assets/data/credits-profile/#{game['slug']}.json")
        stats = File.file?(path) ? JSON.parse(File.read(path)) : {}
        game.merge('url' => "/credits/#{game['slug']}/", 'stats' => stats['coverage'] || {}, 'team' => stats['team_size'] || {})
      end
      posts = @site.posts.docs.to_h { |post| [File.basename(post.path, File.extname(post.path)), post] }
      recovered = Array(@config['recent_sources']).map do |entry|
        post = posts.fetch(entry['stem']) # Broken editorial references fail the build.
        interview_row(post).merge(entry)
      end
      @site.data['en_discovery'] = {
        'interview_count' => (metrics['kind_interview'] || {})['value'], 'people_count' => (metrics['people'] || {})['value'],
        'game_count' => (metrics['credits_games'] || {})['value'], 'scan_count' => (metrics['kind_scan'] || {})['value'],
        'japanese_count' => (metrics['lang_ja'] || {})['value'], 'profile_count' => people.size,
        'people' => people.sort_by { |person| [-person['interviews'], person['name_en'] || person['name']] }.first(24),
        'featured_people' => Array(@config['featured_people']).map { |slug| people.find { |person| person['slug'] == slug } }.compact,
        'games' => games.sort_by { |game| [game['year'].to_s, game['slug']] },
        'major_games' => Array(@config['major_games']).map { |slug| games.find { |game| game['slug'] == slug } }.compact,
        'eras' => eras, 'english_originals' => rows.select { |row| row['original_en'] }.sort_by { |row| row['year'] }.reverse.first(8),
        'english_translations' => rows.select { |row| row['en_url'] }.sort_by { |row| [row['post'].date, row['url']] },
        'recent_sources' => recovered,
        'tiles' => tiles(@site.posts.docs)
      }
      @site.pages.select { |page| page.data['layout'] == 'english-discovery' }.each do |page|
        page.data['discovery_schema'] = schema(page)
      end
    end

    # The shelf tiles with the number of posts each one stands for (see _data/english_discovery.yml).
    def tiles(posts)
      posts = posts.reject { |post| post.data['search'] == false }
      Array(@config['tiles']).map do |tile|
        criteria = %w[archive_types legacy_blog tag pub].select { |key| tile[key] }
        count = criteria.empty? ? nil : posts.count { |post| tile_match?(tile, post.data) }
        tile.merge('count' => count)
      end
    end

    def tile_match?(tile, data)
      source = data['source'].is_a?(Hash) ? data['source'] : {}
      text = [data['publication'], source['title'], data['title']].compact.join(' ')
      return false if tile['archive_types'] && !tile['archive_types'].include?(data['archive_type'])
      return false if tile['legacy_blog'] && data['gf_legacy_blog'] != tile['legacy_blog']
      return false if tile['tag'] && !Array(data['tags']).include?(tile['tag'])
      return false if tile['pub'] && tile['pub'].none? { |word| text.include?(word) }
      true
    end

    # The first few pictures of the entry's own text (a recruitment page's key visual and photographs, a
    # magazine's inline plates): what a card shows when the entry names no cover of its own, instead of
    # its collection's single stand-in picture.
    BODY_IMAGE = %r{(?<![\w/])/?(assets/(?:img|images)/[^"'()\s<>]+\.(?:jpe?g|png|webp))}i
    SKIP_IMAGE = /loading|icon|logo|btn|button|arrow|spacer|bullet/i

    def body_images(post)
      items = %w[translation_segments parallel_items].flat_map { |key| Array(post.data[key]) }
      items = items.select { |item| item.is_a?(Hash) && item['type'].to_s == 'image' }
      paths = items.map { |item| item['image'] || item['src'] || item['original'] }.compact.map(&:to_s)
      paths += post.content.to_s.scan(BODY_IMAGE).flatten if post.respond_to?(:content)
      paths.map { |path| path.sub(%r{\A/?}, '/') }
           .select { |path| path.match?(%r{\A/assets/(?:img|images)/.+\.(?:jpe?g|png|webp)\z}i) && !path.match?(SKIP_IMAGE) }
           .uniq.first(3)
    end

    def interview_row(post)
      data = post.data
      source = data['source'].is_a?(Hash) ? data['source'] : {}
      language = (data['original_lang'] || data['original_language'] || source['language'] || data['source_language']).to_s.downcase
      url = [data['original_link'], data['original_url'], data['source_url'], source['url'], data['source'].is_a?(String) ? data['source'] : nil].find { |value| value.to_s.match?(%r{\Ahttps?://}) }
      people = Array((data['entities'] || {})['people']).filter_map { |name| @identities.values.find { |identity| identity['aliases'].include?(name) } }
      works = Array((data['entities'] || {})['works']).filter_map { |name| @games.find { |game| [game['work'], game['title_zh'], game['title']].include?(name) } }.uniq
      stem = File.basename(post.path, File.extname(post.path))
      canonical_outlet = (@lang_home['outlets'] || {})[stem]
      source_name = canonical_outlet || data['publication'] || source['publication'] || data['source_name'] || 'Archive source'
      english = %w[en en-us en-gb english 英语 英文].include?(language) && !url.nil?
      translated = data['english'].is_a?(Hash) # an English translation on the post's own page (tools/add-english.py)
      canonical_title = (@lang_home['titles'] || {})[stem]
      title = if translated
                data['english']['title']
              elsif canonical_title
                canonical_title
              elsif english && !data['original_title'].to_s.empty?
                data['original_title']
              else
                subjects = people.first(3).map { |person| person['name_en'] || person['name'] }
                subjects = works.first(2).map { |game| game['title'] } if subjects.empty?
                "#{source_name} — #{subjects.empty? ? 'Developer Interview' : subjects.join(', ')}"
              end
      kind = if data['archive_type'] == 'scan_translation' then 'scan'
             elsif %w[gamefreak_director_column gamefreak_masuda_lineblog gamefreak_legacy_blog].include?(data['archive_type']) then 'blog'
             else 'interview'
             end
      { 'url' => data['canonical_url'] || post.url, 'title' => title, 'post' => post, 'kind' => kind, 'images' => body_images(post), 'chinese_title' => data['title'],
        'year' => post.date.year, 'source' => source_name, 'people' => people,
        'works' => works.map { |game| game['title'] }, 'original_en' => english,
        'original_url' => url, 'original_language' => language,
        'en_url' => (translated ? "#{data['canonical_url'] || post.url}?lang=en" : nil),
        'summary' => (translated ? data['english']['dek'] : nil),
        'ja_url' => (@site.data['ja_edition'] || {})[stem],
        'chinese_translation' => data['archive_type'].to_s.end_with?('_translation') ||
          !data['translator'].to_s.empty? || !data['translation_segments'].nil? || !data['parallel_items'].nil? }
    end

    def schema(page)
      root = absolute('/en/')
      url = absolute(page.url)
      graph = [{ '@type' => 'CollectionPage', '@id' => "#{url}#page", 'url' => url,
                 'name' => page.data['title'], 'description' => page.data['description'],
                 'inLanguage' => 'en', 'isPartOf' => { '@id' => "#{root}#website" } }]
      if page.url == '/en/'
        graph << { '@type' => 'WebSite', '@id' => "#{root}#website", 'url' => root,
                   'name' => 'Poke Amice Docs', 'inLanguage' => 'en',
                   'description' => page.data['description'] }
      end
      { '@context' => 'https://schema.org', '@graph' => graph }
    end

    def absolute(path)
      return path if path.match?(%r{\Ahttps?://})
      "#{@site.config['url'].to_s.sub(%r{/$}, '')}#{@site.config['baseurl']}#{path}"
    end
  end
end

class EnglishDiscoveryGenerator < Jekyll::Generator
  priority :normal
  def generate(site)
    PokeAmice::EnglishDiscovery.new(site).apply
  end
end

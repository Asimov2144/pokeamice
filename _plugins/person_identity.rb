# frozen_string_literal: true

require 'cgi'

module PokeAmice
  # One sourced identity projection for head metadata, visible anchors and search.
  # Missing romanizations are left missing; slugs are never used as names.
  module PersonIdentity
    def self.names(registry, credits = {}, page = {})
      candidates = [registry['name_en'], *Array(registry['aliases']), registry['name'], credits['name']].compact
      english = candidates.find { |name| name.match?(/\p{Latin}/) && !name.match?(/[\p{Han}\p{Hiragana}\p{Katakana}]/) }
      chinese = [registry['name_zh'], registry['name'], page['person']].compact.find { |name| name.match?(/\p{Han}/) }
      japanese = [registry['name_ja'], credits['kanji'], *Array(registry['aliases']), credits['kana']].compact.find do |name|
        name.match?(/[\p{Han}\p{Hiragana}\p{Katakana}]/) && (name != chinese || name == credits['kanji'] || name == registry['name_ja'])
      end
      { 'name_en' => english, 'name_ja' => japanese, 'name_zh' => chinese }
    end

    def self.records(site)
      Array(site.data['people']).reject { |record| %w[character figure].include?(record['kind']) }.to_h do |record|
        credit = (site.data['credits_people'] || {})[record['slug']] || {}
        identity = names(record, credit).merge('slug' => record['slug'], 'name' => record['name'], 'url' => "/people/#{record['slug']}/")
        identity['aliases'] = [record['name'], *Array(record['aliases']), *identity.values_at('name_zh', 'name_ja', 'name_en'), credit['name'], credit['kana']].compact.uniq
        identity['label'] = [identity['name_zh'] || record['name'], identity['name_en']].compact.uniq.join(' · ')
        [record['slug'], identity]
      end
    end

    # Keep Jekyll::Document indexes outside site.data so Liquid drops do not
    # carry live document arrays inside site.data on every page render.
    def self.store_index(site, index)
      @indexes = { site.object_id => index }
    end

    def self.index_for(site)
      (@indexes || {})[site.object_id] || {}
    end
  end

  module PersonIdentityFilters
    def person_identity(value)
      data = @context.registers[:site].data
      identities = data['person_identities'] || {}
      identities[value] || identities[(data['person_identity_aliases'] || {})[value]]
    end

    def person_record(value)
      data = @context.registers[:site].data
      identity = person_identity(value)
      return (data['person_records'] || {})[identity['slug']] if identity

      # Portraits of characters/cited figures can still appear without a profile link.
      Array(data['people']).find { |record| record['name'] == value }
    end

    def person_posts(name)
      (PokeAmice::PersonIdentity.index_for(@context.registers[:site])[:posts] || {})[name] || []
    end

    def person_mentions(name)
      (PokeAmice::PersonIdentity.index_for(@context.registers[:site])[:mentions] || {})[name] || []
    end

    def person_quotes(name)
      (@context.registers[:site].data['person_quotes'] || {})[name] || []
    end

    def post_by_stem(stem)
      return nil if stem.nil? || stem.to_s.empty?

      (PokeAmice::PersonIdentity.index_for(@context.registers[:site])[:stems] || {})[stem.to_s]
    end

    # Staff rolls are generated HTML. Enrich their existing links at render time
    # instead of rewriting ninety-three generated files or duplicating name logic.
    def person_links(html)
      identities = @context.registers[:site].data['person_identities'] || {}
      base = @context.registers[:site].config['baseurl'].to_s
      html.to_s.gsub(%r{(<a\b[^>]*\bhref=["'])(/people/([^/"']+)/)(["'][^>]*>)([^<]*)(</a>)}i) do
        before, path, slug, attrs, text, close = Regexp.last_match.captures
        identity = identities[slug]
        "#{before}#{base}#{path}#{attrs}#{identity ? CGI.escapeHTML(identity['label']) : text}#{close}"
      end
    end
  end
end

Liquid::Template.register_filter(PokeAmice::PersonIdentityFilters)

class PersonIdentityGenerator < Jekyll::Generator
  priority :highest

  def generate(site)
    site.data['person_identities'] = PokeAmice::PersonIdentity.records(site)
    site.data['person_records'] = Array(site.data['people']).to_h { |record| [record['slug'], record] }
    site.data['person_profiles'] = Array(site.data['people_profiles']).to_h { |record| [record['slug'], record] }
    site.data['credits_games_by_slug'] = Array(site.data['credits_games']).to_h { |record| [record['slug'], record] }
    site.data['works_by_name'] = Array(site.data['works']).to_h { |record| [record['name'], record] }
    site.data['person_identity_aliases'] = {}
    site.data['person_identities'].each do |slug, identity|
      identity['aliases'].each { |name| site.data['person_identity_aliases'][name] ||= slug }
    end

    posts_by_stem = {}
    posts_by_person = Hash.new { |hash, key| hash[key] = [] }
    mentions_by_person = Hash.new { |hash, key| hash[key] = [] }
    docs = site.respond_to?(:posts) && site.posts ? Array(site.posts.docs) : []
    docs.reverse_each do |post|
      stem = File.basename(post.path.to_s, File.extname(post.path.to_s))
      posts_by_stem[stem] = post unless stem.empty?
      entities = post.data['entities']
      if entities.is_a?(Hash)
        Array(entities['people']).uniq.each { |name| posts_by_person[name] << post }
      end
      mentions = post.data['mentions']
      if mentions.is_a?(Hash)
        Array(mentions['people']).uniq.each { |name| mentions_by_person[name] << post }
      end
    end
    posts_by_person.default_proc = nil
    mentions_by_person.default_proc = nil
    PokeAmice::PersonIdentity.store_index(
      site,
      stems: posts_by_stem,
      posts: posts_by_person,
      mentions: mentions_by_person
    )

    quotes_by_speaker = Hash.new { |hash, key| hash[key] = [] }
    raw_quotes = site.data['quotes']
    Array(raw_quotes.is_a?(Hash) ? raw_quotes['quotes'] : raw_quotes).each_with_index do |quote, idx|
      speaker = quote['speaker']
      next if speaker.nil? || speaker.empty?

      post = posts_by_stem[quote['post'].to_s]
      quotes_by_speaker[speaker] << [quote['score'].to_i, idx, quote.merge('post_url' => post&.url)]
    end
    site.data['person_quotes'] = quotes_by_speaker.transform_values do |items|
      items.sort_by { |score, idx, _| [-score, idx] }.map(&:last)
    end
  end
end

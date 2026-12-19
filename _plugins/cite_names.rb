# frozen_string_literal: true

module PokeAmice
  # A name, a desk or a publication in the language of the original, for a quotation of the original
  # (_includes/cite-data.html -> assets/js/cite.js). A quote card of the Japanese text names
  # 増田順一 and ファミ通, not 增田顺一 and Fami通.
  #
  # A person, in order:
  #   1. _data/cite_names.yml `people` - written by hand, where the library is silent or wrong;
  #   2. in Japanese, the staff rolls' `kanji` (_data/credits_people.yml), else the library's first
  #      alias written in kana or Han characters (_data/people.yml);
  #   3. in English, the library's first alias in Latin letters with a space in it, else the
  #      rolls' `name`.
  # Anything else - a desk, a magazine speaking as itself - is looked up whole in `labels`, and
  # failing that has the words listed in `terms` replaced in it. Nothing is guessed: with none of
  # these the answer is empty and the card keeps the page's own wording.
  module CiteNames
    KANA = /[\u3040-\u30ff]/.freeze
    HAN = /[\u3400-\u9fff]/.freeze
    LATIN_NAME = /\A[A-Za-z\u00c0-\u024f .'\-]+\z/.freeze
    CJK_GAP = /(?<=[\u3040-\u30ff\u3400-\u9fff])[ \u3000]+(?=[\u3040-\u30ff\u3400-\u9fff])/.freeze

    class << self
      def name(data, who, lang)
        who = who.to_s.strip
        return '' if who.empty? || !%w[ja en].include?(lang)

        table = data['cite_names'] || {}
        by_hand = ((table['people'] || {})[who] || {})[lang] || ((table['labels'] || {})[who] || {})[lang]
        return by_hand.to_s if by_hand

        person = record(data, who)
        return of_person(data, person, lang) if person

        swapped = terms(data, who, lang)
        swapped == who ? '' : swapped
      end

      # the words of `text` that have a usual name in `lang`, replaced; the rest as it stands
      def terms(data, text, lang)
        out = text.to_s.dup
        return out unless %w[ja en].include?(lang)

        Array((data['cite_names'] || {})['terms']).each do |row|
          zh = row['zh'].to_s
          next if zh.empty? || !out.include?(zh) || !row.key?(lang)

          out = out.gsub(zh, row[lang].to_s)
        end
        out.gsub(/\s{2,}/, ' ').strip
      end

      private

      def record(data, who)
        @people ||= {}
        index = @people[data['people'].object_id] ||= begin
          map = {}
          Array(data['people']).each { |p| map[p['name']] ||= p }
          Array(data['people']).each { |p| Array(p['aliases']).each { |a| map[a.to_s] ||= p } }
          map
        end
        slug = (data['person_identity_aliases'] || {})[who]
        (slug && Array(data['people']).find { |p| p['slug'] == slug }) || index[who]
      end

      def of_person(data, person, lang)
        rolls = (data['credits_people'] || {})[person['slug']] || {}
        aliases = Array(person['aliases']).map(&:to_s)
        if lang == 'ja'
          found = rolls['kanji'] || aliases.find { |a| a.match?(KANA) || a.match?(HAN) }
          return found.to_s.gsub(CJK_GAP, '')
        end
        # the library's spelling before the rolls': a game's credits can romanise a name its own way (Jun'ichi)
        (aliases.find { |a| a.match?(LATIN_NAME) && a.include?(' ') } || rolls['name']).to_s
      end
    end
  end

  module CiteNamesFilters
    def cite_name(who, lang)
      CiteNames.name(@context.registers[:site].data, who, lang.to_s)
    end

    def cite_terms(text, lang)
      CiteNames.terms(@context.registers[:site].data, text, lang.to_s)
    end
  end
end

Liquid::Template.register_filter(PokeAmice::CiteNamesFilters) if defined?(Liquid::Template)

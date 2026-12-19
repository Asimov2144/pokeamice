# frozen_string_literal: true

require 'cgi'

module PokeAmice
  # An interview post with an `english:` block carries its English beside the Chinese, turn by turn
  # (tools/add-english.py writes it). Both are in the page; data-text-lang on <main> says which one
  # shows (_includes/interview-text-lang.html, .in-zh / .in-en in _text-lang.scss). Where a post has no
  # English these filters hand back the Chinese exactly as it came, so every other page is unchanged.
  module BilingualFilters
    # {{ item.pull | bi: item.pull_en }} - the second is plain text
    def bi(native, english)
      en = english.to_s.strip
      return native if en.empty? || en == native.to_s.strip

      %(<span class="in-zh">#{native}</span><span class="in-en" lang="en">#{CGI.escapeHTML(en)}</span>)
    end

    # A speaker's name in English: the post's own list first, then the people registry. Nil without an
    # English block, and the name as it stands where nobody has recorded a romanization.
    def speaker_en(name, english)
      return nil unless english.is_a?(Hash) && !name.to_s.empty?

      data = @context.registers[:site].data
      slug = (data['person_identity_aliases'] || {})[name] || name
      identity = (data['person_identities'] || {})[slug] || {}
      (english['names'] || {})[name] || (data.dig('ed_ui', 'en', 'names') || {})[name] || identity['name_en'] || name
    end

    # 拉普拉斯 -> Lapras, and the small print on the card (洗翠的样子 -> Hisuian Form): _data/pokemon_en.yml
    def pokemon_en(value, english)
      return nil unless english.is_a?(Hash) && !value.to_s.empty?

      list = @context.registers[:site].data['pokemon_en'] || {}
      (list['names'] || {})[value] || (list['notes'] || {})[value]
    end
  end
end

Liquid::Template.register_filter(PokeAmice::BilingualFilters)

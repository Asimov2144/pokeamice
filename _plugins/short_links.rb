# frozen_string_literal: true

require 'digest'
require 'fileutils'
require 'cgi'

# Short links (2026-12-14): every post and Japanese page gets https://docs.pokeamice.com/s/<code>,
# a static page that sends the reader on to the article. assets/js/cite.js shares and cites with it,
# because the article addresses carry percent-encoded Chinese categories and run to 150 characters.
#
# - <code> is 6 letters from a 32-letter alphabet without l / o / 0 / 1, taken from the SHA-1 of the
#   file's name ("ja/" + name for the Japanese pages), so it never changes while the file keeps its
#   name. A post that is renamed, or a new one whose code is taken, pins one with `short: abcdef`
#   in its front matter. Two pages with one code fail the build.
# - The fragment travels: #8 opens paragraph §8 (#segment-8), #p2 opens scan page 2 (#scan-page-2),
#   anything else is passed on as it is.
# - The page is written straight into _site/s/<code>.html after the site is written (GitHub Pages
#   serves it at /s/<code>), so it is in no collection, sitemap, search index or page list. It copies
#   the article's share title, description and picture, so a link preview shows the article.
# - doc.data['short_url'] carries the address to _includes/cite-data.html.
module PokeAmice
  module ShortLinks
    ALPHABET = 'abcdefghijkmnpqrstuvwxyz23456789'
    LENGTH = 6 # 5 letters already had one clash among the first 1,480 pages

    def self.code(key)
      bits = Digest::SHA1.digest(key).unpack1('B*')
      (0...LENGTH).map { |i| ALPHABET[bits[i * 5, 5].to_i(2)] }.join
    end

    def self.docs(site)
      site.posts.docs + (site.collections['ja']&.docs || [])
    end

    def self.key(doc)
      (doc.collection.label == 'posts' ? '' : "#{doc.collection.label}/") + doc.basename_without_ext
    end
  end

  class ShortLinkGenerator < Jekyll::Generator
    priority :lowest

    def generate(site)
      base = site.config['url'].to_s.chomp('/') + site.baseurl.to_s
      taken = {}
      ShortLinks.docs(site).each do |doc|
        pinned = doc.data['short'].to_s.strip
        code = pinned.empty? ? ShortLinks.code(ShortLinks.key(doc)) : pinned
        unless code.match?(/\A[a-z0-9-]{3,24}\z/)
          raise "short link: #{doc.relative_path} pins `short: #{code}` - use 3-24 lowercase letters or digits"
        end
        if (other = taken[code])
          raise "short link: #{doc.relative_path} and #{other.relative_path} both get /s/#{code} - " \
                'pin a different code on the newer one with `short: <code>` in its front matter'
        end
        taken[code] = doc
        doc.data['short_code'] = code
        doc.data['short_url'] = "#{base}/s/#{code}"
      end
      site.config['short_link_count'] = taken.size
    end
  end

  Jekyll::Hooks.register :site, :post_write do |site|
    dir = File.join(site.dest, 's')
    FileUtils.mkdir_p(dir)
    base = site.config['url'].to_s.chomp('/') + site.baseurl.to_s
    ShortLinks.docs(site).each do |doc|
      code = doc.data['short_code'] or next
      File.write(File.join(dir, "#{code}.html"), ShortLinkPage.html(doc, base), mode: 'w', encoding: 'UTF-8')
    end
  end

  module ShortLinkPage
    META = %w[og:title og:description og:image og:image:width og:image:height og:site_name og:type
              twitter:card twitter:image].freeze

    # the article's own share tags, read back from its rendered page
    def self.share_tags(output)
      return [] unless output

      head = output[/<head.*?<\/head>/m] || ''
      META.filter_map do |prop|
        head[/<meta (?:property|name)="#{Regexp.escape(prop)}" content="[^"]*">/]
      end
    end

    def self.html(doc, base)
      path = doc.url
      full = base + path
      title = CGI.escapeHTML(doc.data['title'].to_s)
      lang = doc.collection.label == 'ja' ? 'ja' : 'zh-CN'
      go = path.to_json
      # a post with an English translation passes the asked-for language on (?lang=en, assets/js/cite.js)
      go += '+(/[?&]lang=en\b/.test(location.search)?"?lang=en":"")' if doc.data['english']
      <<~HTML
        <!DOCTYPE html>
        <html lang="#{lang}"><head><meta charset="utf-8">
        <title>#{title}</title>
        <meta name="robots" content="noindex">
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <link rel="canonical" href="#{full}">
        <meta property="og:url" content="#{full}">
        #{share_tags(doc.output).join("\n")}
        <script>(function(){var h=location.hash,m;if((m=/^#(\\d+)$/.exec(h)))h="#segment-"+m[1];else if((m=/^#p(\\d+)$/.exec(h)))h="#scan-page-"+m[1];location.replace(#{go}+h);})();</script>
        <noscript><meta http-equiv="refresh" content="0; url=#{path}"></noscript>
        </head><body><p><a href="#{path}">#{title}</a></p></body></html>
      HTML
    end
  end
end

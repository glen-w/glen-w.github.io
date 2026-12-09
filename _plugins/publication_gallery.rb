# frozen_string_literal: true

module Jekyll
  module PublicationGalleryFilters
    PUBLICATION_IMAGE_EXTS = %w[.jpg .jpeg .png .webp .gif].freeze

    # Resolve a gallery basename (or filename) to an on-disk publications image name.
    def resolve_publication_image(input)
      name = input.to_s.split('/').last
      return name if name.include?('.')

      site_source = @context.registers[:site].source
      dir = File.join(site_source, 'assets', 'img', 'publications')
      PUBLICATION_IMAGE_EXTS.each do |ext|
        candidate = name + ext
        return candidate if File.exist?(File.join(dir, candidate))
      end

      name + '.jpg'
    end

    # Resolve library preview basename to a file under publication_preview/ or publications/.
    def resolve_publication_preview(input)
      name = input.to_s.split('/').last
      return name if name.include?('://')

      site_source = @context.registers[:site].source
      preview_dir = File.join(site_source, 'assets', 'img', 'publication_preview')
      pub_dir = File.join(site_source, 'assets', 'img', 'publications')

      stem = name.include?('.') ? File.basename(name, File.extname(name)) : name

      PUBLICATION_IMAGE_EXTS.each do |ext|
        candidate = stem + ext
        return candidate if File.exist?(File.join(preview_dir, candidate))
      end

      PUBLICATION_IMAGE_EXTS.each do |ext|
        candidate = stem + ext
        return candidate if File.exist?(File.join(pub_dir, candidate))
      end

      stem + '.jpeg'
    end
  end
end

Liquid::Template.register_filter(Jekyll::PublicationGalleryFilters)
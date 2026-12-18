require "jekyll"
require "open3"
require "fileutils"
require "json"
require "time"

LANGUAGES = %w[en fr].freeze
SETTINGS = YAML.safe_load_file("_config.yml")
SITE_TIME = begin
  commit_date, status = Open3.capture2("git", "log", "-1", "--format=%cI")
  if status.success? && !commit_date.strip.empty?
    commit_date.strip
  elsif ENV["SITE_TIME"] && !ENV["SITE_TIME"].empty?
    ENV["SITE_TIME"]
  else
    Time.now.utc.iso8601
  end
end

task :guard_no_custom_plugins do
  roots = %w[en fr _layouts _includes _data assets]
  candidates = ["_plugins"] + roots.flat_map { |root| Dir.glob("#{root}/**/_plugins") }
  abort "Custom _plugins directories are forbidden" if candidates.any? { |path| File.directory?(path) }
end

def build_language(language, destination, config_files, bases = {})
  section = SETTINGS.fetch("sections").fetch(language)
  source = File.expand_path("_build/#{language}")
  FileUtils.rm_rf(source)
  FileUtils.mkdir_p(source)
  FileUtils.cp_r("#{language}/.", source)
  FileUtils.cp_r(%w[_layouts _includes _data], source)
  FileUtils.cp_r("assets/.", "#{source}/#{section}")

  config = Jekyll.configuration(
    "source" => source,
    "destination" => File.expand_path(destination),
    "config" => config_files.map { |file| File.expand_path(file) },
    "safe" => false,
    "lang" => language,
    "other_lang" => (LANGUAGES - [language]).first,
    "section" => section,
    "baseurl" => bases.fetch(language, ""),
    "time" => SITE_TIME
  )
  config["defaults"] << { "scope" => { "path" => "" }, "values" => { "language" => language } }
  config["origins"] = config.fetch("hosts").dup
  if config["staging"]
    config["origins"] = bases.transform_values { |path| config.fetch("staging_host") + path }
  end
  config["url"] = config["staging_host"] || config["hosts"].fetch(language)
  # GCWeb resolves relative breadcrumb links against the theme website.
  config["defaults"].each do |rule|
    Array(rule.dig("values", "breadcrumbs")).each do |crumb|
      crumb["link"] = config["origins"][language] + crumb["link"] if crumb["link"].start_with?("/")
    end
  end
  Jekyll::Site.new(config).process
end

desc "Build both production language sites"
task build: :guard_no_custom_plugins do
  ENV["JEKYLL_ENV"] = "production"
  LANGUAGES.each do |language|
    build_language(language, "_site/#{language}", ["_config.yml"])
  end
end

desc "Build both preview language sites"
task staging: :guard_no_custom_plugins do
  abort "Set JEKYLL_ENV to staging." unless ENV["JEKYLL_ENV"] == "staging"

  pr_number = ENV.fetch("PR_NUMBER", "")
  abort "Set PR_NUMBER to a positive pull request number." unless pr_number.match?(/\A[1-9][0-9]*\z/)

  parser = File.expand_path(".github/scripts/parse_target.sh", __dir__)
  paths, status = Open3.capture2(
    "bash", "-c", 'source "$1" && parse_preview_target "$2" && printf "%s\n" "$EN_DIR" "$FR_DIR"',
    "parse_target", parser, ENV.fetch("PREVIEW_HOST_REPO", "")
  )
  abort "Set PREVIEW_HOST_REPO to a valid preview target." unless status.success?

  bases = LANGUAGES.zip(paths.lines(chomp: true)).to_h.transform_values do |path|
    "/#{path}/pr-preview/pr-#{pr_number}"
  end
  LANGUAGES.each do |language|
    destination = "_staging/#{language}"
    build_language(language, destination, %w[_config.yml _config.staging.yml], bases)
    sh "python3", ".github/scripts/staging_asset_rewrite.py", "--root", destination,
       "--baseurl", bases.fetch(language)
  end
  # The gate receives only one baseurl on its command line.
  preview = YAML.safe_load_file("_config.staging.yml")
  swaps = bases.to_h { |lang, path| [preview.fetch("staging_host") + path, SETTINGS["hosts"][lang]] }
  tracking = %w[analytics provider adobe tracking_id]
  swaps[preview.dig(*tracking)] = SETTINGS.dig(*tracking)
  File.write("_build/preview-swaps.json", JSON.generate(swaps))
end

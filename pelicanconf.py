AUTHOR = 'Bennet'
SITENAME = "Bennet's Blog"
SITEURL = ""

PATH = "content"

TIMEZONE = 'Europe/Berlin'

DEFAULT_LANG = 'De'

# Feed generation is usually not desired when developing
FEED_ALL_ATOM = None
CATEGORY_FEED_ATOM = None
TRANSLATION_FEED_ATOM = None
AUTHOR_FEED_ATOM = None
AUTHOR_FEED_RSS = None

# Blogroll
LINKS = (
    #("Pelican", "https://getpelican.com/"),
)

# Social widget
SOCIAL = (
    #("You can add links in your config file", "#"),
)

DEFAULT_PAGINATION = 10

# Uncomment following line if you want document-relative URLs when developing
# RELATIVE_URLS = True

THEME = "./theme"

MARKDOWN = {
    'extension_configs': {
        'markdown.extensions.codehilite': {"css_class": "highlight"},
        'markdown.extensions.extra': {},
        'markdown_include.include': {
            'base_path': 'content'
        },
        'markdown_kroki': {
            'kroki_url': 'http://localhost:8000',
            'img_src': 'data'
        },
    },
}

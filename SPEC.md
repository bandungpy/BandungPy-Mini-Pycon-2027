# BandungPy Mini Pycon Website

## Language
both bahasa and english (add toggle Language)

## Based Color
- primary: #ffffff
- secondary: #263F93
- font-family: can you search font that suite that color

## Database
no database for now

## Website
### Layout
- Navbar all link to page
- Footer text BandungPy - 2027
### Index Page /
- Hero section
  - Title "Ngarumpy"
  - subtitle "BandungPy mini pycon 2027"
  - generate image in svg people doing discussion
- Location & dates
  - Venue Photo (set it to blank for now)
  - location: TBA
  - dates: 2027-06-26
- Call For Speaker
  - talk format 30 minute + Q&A
  - add button opening soon
- contacts
```python
from typing import TypedDict


class Contact(TypedDict):
    label: str
    value: str
    href: str


class TelegramAdmin(TypedDict):
    label: str
    href: str


contacts: list[Contact] = [
    {
        "label": "Instagram",
        "value": "@bandungpy",
        "href": "https://instagram.com/bandungpy",
    },
    {
        "label": "Twitter / X",
        "value": "@bandungpy",
        "href": "https://twitter.com/bandungpy",
    },
    {
        "label": "Facebook",
        "value": "fb.me/bandungpy",
        "href": "https://fb.me/bandungpy",
    },
    {
        "label": "Telegram",
        "value": "t.me/bandungpy",
        "href": "https://t.me/bandungpy",
    },
    {
        "label": "Email",
        "value": "bandungpy@gmail.com",
        "href": "mailto:bandungpy@gmail.com",
    },
    {
        "label": "PythonID",
        "value": "halo@python.or.id",
        "href": "mailto:halo@python.or.id",
    },
]

telegram_admins: list[TelegramAdmin] = [
    {"label": "@BimaAdi419", "href": "https://t.me/BimaAdi419"},
    {"label": "@Ariahadid", "href": "https://t.me/Ariahadid"},
]
```

### Code of Conduct /code-of-conduct
- contains code of conduct with text from ./code-of-conduct.md


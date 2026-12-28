# cdm-calendar-mirror

Weekly mirror of the [Children's Discovery Museum of San Jose](https://www.cdm.org/calendar/) events calendar as a plain ICS feed — so calendar apps and home-automation servers can subscribe without hitting the museum's website directly.

## Why this exists

`cdm.org` sits behind aggressive Cloudflare protection that returns **HTTP 403** to most automated clients — home networks, cloud runners, and home-assistant servers alike. There's no captcha to solve; it's an IP-level block. This repo re-publishes the museum's official ICS feed from an unblocked path so you can subscribe once and forget about it.

## Use it

**ICS URL** (stable, refreshes weekly):

```
https://raw.githubusercontent.com/xydac/cdm-calendar-mirror/main/museum.ics
```

Works with anything that accepts an ICS URL:

- **Home Assistant** → Settings → Devices & services → Add Integration → **Remote Calendar** → paste the URL above (polls every 24 h)
- **Google Calendar** → Other calendars → **+** → *From URL* → paste the URL
- iOS/Android calendar subscription, Pluggable, Fantastical, etc.

## How it works

1. A GitHub Action runs **every Monday at 06:17 UTC**.
2. It fetches the official feed (`https://www.cdm.org/calendar/?ical=1`) through the **Internet Archive's Save-Page-Now** service — whose fetchers are not blocked — then pulls the raw archived bytes (`web/<timestamp>id_/…`).
3. It extracts the `VCALENDAR` block, decodes HTML entities, and validates the result (balanced `VEVENT`s, required RFC 5545 properties) before committing `museum.ics`.
4. If a fetch ever fails, the **last good copy stays in place** — the mirror never ships a broken feed.

The Action also tries a direct fetch first, so if the museum ever relaxes their Cloudflare rules the mirror quietly switches back to the source.

## Data & attribution

All events come from the museum's public events calendar; this is an unofficial convenience mirror. For official information, hours, and tickets, see [cdm.org](https://www.cdm.org).

---

⭐ **Using this mirror? Please star the repo** — it's a cheap way to let me know people find it useful, and it keeps this running.
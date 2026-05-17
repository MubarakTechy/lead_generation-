import re
import requests
from bs4 import BeautifulSoup

EMAIL_REGEX = re.compile(r'[a-zA-Z0-9._%+\-]+@[a-zA-Z0-9.\-]+\.[a-zA-Z]{2,}')

CONTACT_PATHS = ['', '/contact', '/contact-us', '/about', '/about-us', '/reach-us']

BLACKLIST = [
    'example.com', 'sentry.io', 'wixpress.com', 'squarespace.com',
    'wordpress.com', 'schema.org', 'google.com', 'apple.com',
    'yourmail.com', 'domain.com', 'email.com', 'sampleemail.com',
    'facebook.com', 'instagram.com', 'twitter.com', 'tiktok.com',
]

HEADERS = {
    'User-Agent': (
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64) '
        'AppleWebKit/537.36 (KHTML, like Gecko) '
        'Chrome/120.0.0.0 Safari/537.36'
    )
}


def is_valid_email(email):
    domain = email.split('@')[-1].lower()
    if any(b in domain for b in BLACKLIST):
        return False
    if domain.endswith(('.png', '.jpg', '.gif', '.svg', '.css', '.js')):
        return False
    return True


def extract_emails_from_text(text):
    emails = EMAIL_REGEX.findall(text)
    return list({e.lower() for e in emails if is_valid_email(e)})


def pick_best_email(emails):
    priority = ['info@', 'contact@', 'hello@', 'support@', 'admin@', 'enquiries@', 'mail@']
    for prefix in priority:
        for email in emails:
            if email.startswith(prefix):
                return email
    return emails[0] if emails else None


# ── 1. Scrape business website ──────────────────────────────
def find_email_from_website(website_url):
    if not website_url:
        return None

    if not website_url.startswith('http'):
        website_url = 'https://' + website_url

    base = website_url.rstrip('/')
    found = []

    for path in CONTACT_PATHS:
        try:
            r = requests.get(base + path, timeout=6, headers=HEADERS)
            if r.status_code == 200:
                found.extend(extract_emails_from_text(r.text))
                if found:
                    break
        except Exception:
            continue

    return pick_best_email(found)


# ── 2. Search Facebook for business page ────────────────────
def find_facebook_page(business_name, city=""):
    """
    Use Google to find the Facebook page URL for this business.
    Google indexes Facebook pages publicly.
    """
    query = f'{business_name} {city} site:facebook.com'
    search_url = f'https://www.google.com/search?q={requests.utils.quote(query)}'

    try:
        r = requests.get(search_url, timeout=8, headers=HEADERS)
        soup = BeautifulSoup(r.text, 'html.parser')

        for a in soup.find_all('a', href=True):
            href = a['href']
            # Extract actual URL from Google redirect
            if 'facebook.com' in href and '/url?q=' in href:
                actual = href.split('/url?q=')[1].split('&')[0]
                if 'facebook.com' in actual and 'facebook.com/search' not in actual:
                    return actual
            # Direct facebook link
            if href.startswith('https://www.facebook.com/') and 'search' not in href:
                if len(href.split('/')) >= 4:
                    return href

    except Exception:
        pass

    return None


# ── 3. Scrape Facebook page for email ───────────────────────
def find_email_from_facebook(business_name, city=""):
    fb_url = find_facebook_page(business_name, city)
    if not fb_url:
        return None, None

    # Try the /about page
    about_url = fb_url.rstrip('/') + '/about'

    for url in [about_url, fb_url]:
        try:
            r = requests.get(url, timeout=8, headers=HEADERS)
            if r.status_code == 200:
                emails = extract_emails_from_text(r.text)
                if emails:
                    return pick_best_email(emails), fb_url
        except Exception:
            continue

    return None, fb_url


# ── 4. Main entry point ──────────────────────────────────────
def find_email(website_url=None, business_name=None, city=None):
    """
    Try website first, then Facebook if no website or no email found.
    Returns dict: { email, source, facebook_url }
    """
    result = {
        'email': None,
        'source': None,
        'facebook_url': None,
    }

    # Try website first
    if website_url:
        email = find_email_from_website(website_url)
        if email:
            result['email'] = email
            result['source'] = 'website'
            return result

    # Fall back to Facebook
    if business_name:
        email, fb_url = find_email_from_facebook(business_name, city or '')
        result['facebook_url'] = fb_url
        if email:
            result['email'] = email
            result['source'] = 'facebook'

    return result
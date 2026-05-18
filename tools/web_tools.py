import webbrowser
import urllib.parse
from utils.logger import logger

def search_web(query: str, platform: str = "google"):
    """Searches the web on the specified platform (google, youtube, stackoverflow)."""
    logger.info(f"Searching {platform} for: {query}")
    encoded_query = urllib.parse.quote(query)
    
    urls = {
        "google": f"https://www.google.com/search?q={encoded_query}",
        "youtube": f"https://www.youtube.com/results?search_query={encoded_query}",
        "stackoverflow": f"https://stackoverflow.com/search?q={encoded_query}",
        "github": f"https://github.com/search?q={encoded_query}",
        "spotify": f"https://open.spotify.com/search/{encoded_query}",
        "linkedin": f"https://www.linkedin.com/search/results/all/?keywords={encoded_query}",
    }
    
    url = urls.get(platform.lower(), urls["google"])
    webbrowser.open(url)
    return f"Opened {platform} search for: {query}"

def open_url(url: str):
    """Opens a specific URL in the default browser."""
    logger.info(f"Opening URL: {url}")
    if not url.startswith('http'):
        url = 'https://' + url
    webbrowser.open(url)
    return f"Opened URL: {url}"

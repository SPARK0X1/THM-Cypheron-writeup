from html.parser import HTMLParser
import urllib.request

class MyParser(HTMLParser):
    def handle_starttag(self, tag, attrs):
        if tag in ["form", "input", "button"]:
            print(tag, dict(attrs))

host = input("Target IP (default 10.130.154.72): ").strip()
if host == "":
    host = "10.130.154.72"

url = "http://" + host + ":5678/form/file-processor"
page = urllib.request.urlopen(url).read().decode(errors="replace")

parser = MyParser()
parser.feed(page)

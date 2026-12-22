import pathlib
from html.parser import HTMLParser
from urllib.parse import urlparse

root=pathlib.Path("portfolio-site")
class Document(HTMLParser):
    def __init__(self):
        super().__init__();self.ids=set();self.hrefs=[];self.h1=0
    def handle_starttag(self, tag, attrs):
        data=dict(attrs)
        if "id" in data:
            assert data["id"] not in self.ids
            self.ids.add(data["id"])
        if tag=="h1": self.h1+=1
        if "href" in data: self.hrefs.append(data["href"])
        assert tag not in ("script","iframe"), "Static demo must not depend on scripts or embeds."

doc=Document();doc.feed((root/"index.html").read_text())
assert doc.h1==1
for href in doc.hrefs:
    if href.startswith("#"): assert href[1:] in doc.ids, href
    elif href.startswith("https://"): assert urlparse(href).hostname in ("github.com","linkedin.com")
    elif href.startswith("mailto:"): assert href=="mailto:siddugarlapati.09@gmail.com"
    else: assert (root/href).is_file(), href
assert {"main","work","experience","skills","contact"}<=doc.ids
assert (root/"style.css").is_file()
print("Portfolio structure, internal anchors, allowed external URLs and local assets passed.")

import json, urllib.request, re, html
pmids = ["41203997","38824268","42143353","17548669"]
out={}
for p in pmids:
    u=("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=%s&retmode=xml"%p)
    x=urllib.request.urlopen(u, timeout=60).read().decode('utf-8')
    texts=re.findall(r'<AbstractText[^>]*>(.*?)</AbstractText>', x, flags=re.S)
    texts=[html.unescape(re.sub(r'<[^>]+>','',t)) for t in texts]
    out[p]=texts
json.dump(out, open('abstracts.json','w'), ensure_ascii=False, indent=1)
for p,t in out.items():
    print(p, len(t), [s[:90] for s in t][:3])

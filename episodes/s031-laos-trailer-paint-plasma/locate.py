import pytesseract, re, sys
from PIL import Image
from pytesseract import Output
def norm(w): return re.sub(r'[^a-z0-9.]','',w.lower())
_cache={}
def find(page, phrase):
    if page not in _cache:
        im=Image.open(f'/home/claude/work/img/p{page}.jpg')
        _cache[page]=pytesseract.image_to_data(im,output_type=Output.DICT)
    d=_cache[page]
    toks=[(norm(w),i) for i,w in enumerate(d['text']) if norm(w)]
    want=[norm(w) for w in phrase.split()]
    for s in range(len(toks)-len(want)+1):
        if all(toks[s+k][0]==want[k] for k in range(len(want))):
            i0=toks[s][1]; i1=toks[s+len(want)-1][1]
            return (min(d['top'][i] for i in range(i0,i1+1)), max(d['top'][i]+d['height'][i] for i in range(i0,i1+1)))
    return None
if __name__=="__main__":
    for page,ph in [(97,"Only in April 1972"),(97,"heat-seeking missile. This"),(97,"proval in August to paint some of its aircraft white."),(97,"Thousands of posters were to be distributed"),(97,"dropped over enemy-held territory."),
                    (98,"NOT FIRE AT THEM."),(98,"from January 1970 through April 1971"),(98,"air ambulance combat loss rate was about 2.5"),(98,"for all Army helicopters. Something"),(98,"1972 and 8 January 1973 the enemy fired eight"),(98,"at white air ambulances."),(98,"dried to a dull charcoal green."),(98,"seeking SA7 missile"),
                    (124,"destroyed, about one out of"),(124,"sions, evacuating 4,200 patients. Six crewmen were killed and four-"),(124,"teen wounded. Ten air ambulances were destroyed, about one out of"),(124,"every ten aircraft lost in the operation."),(124,"By early April the Dust Off")]:
        print(page,ph,find(page,ph))

import pytesseract, sys, json, re
from PIL import Image
from pytesseract import Output
def norm(w): return re.sub(r'[^a-z0-9]','',w.lower())
def find(page, phrase):
    im=Image.open(f'/home/claude/work/img/p{page}.jpg')
    d=pytesseract.image_to_data(im,output_type=Output.DICT)
    toks=[(norm(w),i) for i,w in enumerate(d['text']) if norm(w)]
    want=[norm(w) for w in phrase.split()]
    for s in range(len(toks)-len(want)+1):
        if all(toks[s+k][0]==want[k] for k in range(len(want))):
            i0=toks[s][1]; i1=toks[s+len(want)-1][1]
            return (min(d['top'][i] for i in range(i0,i1+1)), max(d['top'][i]+d['height'][i] for i in range(i0,i1+1)))
    return None
if __name__=="__main__":
    for page,ph in [(93,"More pilots died from"),(93,"In the dry season"),(93,"Once below 1,000"),(94,"Although the enemy would"),(94,"While night magnified"),(107,"Forty-eight years old"),(107,"Four times a day"),(107,"In the midafternoon"),(108,"At least six"),(109,"They had evacuated")]:
        print(page,ph,find(page,ph))

import pytesseract, re, sys
from PIL import Image
from pytesseract import Output
def norm(w): return re.sub(r'[^a-z0-9.]','',w.lower())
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
    for page,ph in [(127,"statistic"),(127,"provement in medical care: in World War II it was 29.3"),(127,"Korea, 26.3 percent; and in Vietnam, only 19 percent."),
                    (127,"the percentage of deaths among those Army soldiers admitted"),(127,"medical facility was 4.5; in Korea, 2.5."),(127,"a road network as bad as that in Korea"),
                    (127,"bulances brought to medical facilities just before"),(127,"Helicopter"),(127,"nam, but without that link"),(127,"staffed and equipped hospitals")]:
        print(page,ph,find(page,ph))

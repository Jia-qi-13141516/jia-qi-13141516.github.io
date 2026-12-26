"""Limit image synchronization to the public cover and the card's portrait slot."""
import base64
from pathlib import Path

FILES = {'cover':'assets/yanan.webp','portrait':'portrait.jpg'}
COMPARE = """async (image, arg) => {
  const current = new Image();
  current.src = arg.previous;
  await Promise.all([image.decode(), current.decode()]);
  const w = image.naturalWidth, h = image.naturalHeight;
  const portrait = arg.kind === 'portrait';
  if (!image.isConnected || !image.getClientRects().length || w*h>20000000 ||
      (portrait ? (Math.abs(w/h-.75)>.016 || w<350) : (w/h<2.6 || w/h>5.5 || w<1000))) {
    return {status: 'unexpected dimensions'};
  }
  const c = document.createElement('canvas');
  c.width=48; c.height=48;
  const ctx=c.getContext('2d',{willReadFrequently:true});
  function pixels(img){
    ctx.clearRect(0,0,48,48);
    ctx.drawImage(img,0,0,48,48);
    return ctx.getImageData(0,0,48,48).data;
  }
  const before=pixels(current), after=pixels(image);
  const delta=before.reduce((n,x,i)=>n+Math.abs(x-after[i]),0)/(48*48*3);
  if(delta < 8) return {status: 'unchanged'};
  // Preserve the full image and its proportions. Never copy EXIF or source URLs.
  c.width=w; c.height=h;
  ctx.drawImage(image,0,0);
  const payload=c.toDataURL(arg.type,0.93);
  if(!payload.startsWith('data:'+arg.type+';base64,'))return {status: 'unsupported format'};
  return {status: 'changed', payload:payload.split(',')[1]};
}"""


def inspect_assets(page, directory):
    for kind,file in FILES.items():
        try:
            if kind=='portrait':
                # The two landscape membership documents are never read out.
                images=page.locator('.page-block-children .docx-image-block img.docx-image')
                if images.count()!=3 or not images.evaluate_all("""imgs=>imgs.every((img,i)=>
                     img.naturalWidth && (i===0 ? img.naturalWidth<img.naturalHeight :
                                                 img.naturalWidth>img.naturalHeight))"""):
                    print('::warning::Portrait slot not uniquely identifiable. Kept existing photo.')
                    continue
                image=images.first
            else:
                image=page.locator('img.doc-cover-image')
                if image.count()!=1:continue
            mime='image/jpeg' if kind=='portrait' else 'image/webp'
            original=base64.b64encode(Path(file).read_bytes()).decode()
            result=image.evaluate(COMPARE,{'kind':kind,'previous':'data:'+mime+';base64,'+original,'type':mime},timeout=8000)
            print('Image check:',kind,result['status'])
            if result['status']=='changed':
                data=base64.b64decode(result['payload'],validate=True)
                if 5000<len(data)<5000000 and data.startswith(b'\xff\xd8' if kind=='portrait' else b'RIFF'):
                    (directory/kind).write_bytes(data)
        except Exception:
            print('::warning::Cannot confirm the public '+kind+' image. Keeping the existing file.')


if __name__=='__main__':
    import sys
    first,second=map(Path,sys.argv[1:])
    for kind,file in FILES.items():
        a,b=first/kind,second/kind
        if a.exists() or b.exists():
            if not (a.exists() and b.exists() and a.read_bytes()==b.read_bytes()):
                raise SystemExit('Image changed during the sync. No publication.')
            Path(file).write_bytes(a.read_bytes())

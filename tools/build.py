"""Rebuild the downloadable gallery, asset manifest and starter book from the canon."""
from pathlib import Path
import hashlib, json

root = Path(__file__).resolve().parents[1]
def write(name, value):
    (root / name).write_text(json.dumps(value, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
c = json.loads((root / 'canon/chet.json').read_text())
assets = []
for folder in ('assets', 'looks'):
    for p in sorted((root / folder).rglob('*.png')):
        assets.append(dict(path=p.relative_to(root).as_posix(),bytes=p.stat().st_size,
                           sha256=hashlib.sha256(p.read_bytes()).hexdigest()))
write('manifest.json', {'identity_version':c['identity_version'],'assets':assets})
book = {
    'title':'Half Past Three', 'character':c['name'], 'fps':24, 'build':'build',
    'subject':c['name'] + '. ' + c['identity'] + ' ' + c['headset'],
    'world':'A deserted railway station at dawn. A brass clock hangs over the platform. Soft light falls through a glass roof.',
    'looks':c['looks'], 'manner':'Chet almost believes his own explanation.',
    'sheet':'../'+c['composite_reference_sheets']['face'],
    'lyric':'lyric.txt','audio':{'song':'audio/song.wav','lead':'audio/lead.wav','rest':'audio/rest.wav'},
    'video_model':'seedance-2.5','defaults':{'lead_in':0.7,'resolution':'720p','aspect_ratio':'16:9'},
    'stills':{'C1':{'prompt':'{subject} {look:classic} {world} Medium close shot. Chet lowers a tiny brass screwdriver, proud of his repair. The clock is behind his shoulder. Match the portrait and angles in the references.',
                     'images':['../'+c['master_portrait'],'../'+c['master_angles']],'aspect':'16:9','quality':'high'}},
    'shots':[{'id':'C1','kind':'sung','first_frame':'frames/C1.png','look':'classic',
              'goal':'His triumphant repair has stopped the railway.',
              'place':'Under the station clock, one hand holding the screwdriver.',
              'camera':'One slow push toward his face.',
              'timeline':[['rest','Chet checks the clock.'],['L01','He lifts the screwdriver proudly.'],
                          ['L02','He glances down the platform and raises one eyebrow.'],
                          ['rest','His hand slowly drops.']]}]}
write('examples/book.json',book)
template = (root/'tools/gallery.template').read_text(encoding='utf-8')
(root/'index.html').write_text(template.replace('CANON_JSON',json.dumps(c).replace('<',r'\u003c')), encoding='utf-8')

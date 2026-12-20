"""Offline tests for device engraving and icon notes."""
from pathlib import Path
import sys
import unittest
import json
import re

from PIL import Image,ImageDraw

STUDIO=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(STUDIO/'factory'))
from legends import glyph,wall_label,wall_tokens,PANEL_MARKS,mixed_legend
from PIL import ImageFont

class Engraving(unittest.TestCase):
    def test_descriptive_tokens(self):
        self.assertEqual(wall_tokens('USB with a laptop icon'),[('text','USB'),('glyph','laptop')])
        self.assertEqual(wall_tokens('laptop / phone icons; 5V 3A (Output)'),
                         [('glyph','laptop'),('glyph','phone'),('text','5V 3A')])
        self.assertEqual(wall_tokens('MASTER R'),[('text','MASTER R')])
        self.assertEqual(wall_tokens('MIC (printed on the top edge)'),[])
        self.assertEqual(wall_tokens('speaker icon (on the top face)'),[])

    def test_symbols(self):
        for name in ['headphones','power','speaker','lock','plug','laptop','tablet','phone',
                     'arrow_left','arrow_right','arrow_up','arrow_down','dot']:
            with self.subTest(name=name):
                img=Image.new('L',(40,40))
                self.assertTrue(glyph(ImageDraw.Draw(img),(8,8,32,32),name,255))
                x,y,r,b=img.getbbox()
                self.assertGreaterEqual(min(x,y),8)
                self.assertLessEqual(max(r,b),33)

    def test_missing_font_glyphs(self):
        shapes=set()
        for symbol in PANEL_MARKS:
            im=Image.new('L',(72,72))
            self.assertTrue(mixed_legend(ImageDraw.Draw(im),(36,36),symbol,255,60,70,ImageFont.load_default))
            self.assertIsNotNone(im.getbbox(),symbol)
            shapes.add(im.tobytes())
        self.assertEqual(len(shapes),len(PANEL_MARKS))
        im=Image.new('L',(96,40))
        self.assertFalse(mixed_legend(ImageDraw.Draw(im),(48,20),'CUE',255,16,90,ImageFont.load_default))

    def test_all_dossier_wall_labels(self):
        printed=0
        for path in (STUDIO.parent/'device-dossiers').glob('*/dossier.json'):
            d=json.loads(path.read_text())
            for key in ('front','rear','left','right'):
                for p in (d.get(key+'_panel') or {}).get('controls',[]):
                    label=p.get('label')
                    if not label or not isinstance(label,str):continue
                    img=Image.new('L',(130,30))
                    calls=[]
                    ok=wall_label(ImageDraw.Draw(img),(65,15),label,255,16,100,
                                  lambda draw,xy,s,*rest:calls.append(s))
                    self.assertNotRegex(' '.join(calls).lower(),r'\b(?:icons?|printed|top face)\b')
                    if re.search(r'\bicons?\b',label,re.I) and 'top face' not in label:
                        printed+=1
                        self.assertTrue(ok,(path.parent.name,p['id']))
                        self.assertIsNotNone(img.getbbox(),(path.parent.name,p['id']))
                    elif 'top edge' in label or 'top face' in label:
                        self.assertFalse(ok)
        self.assertGreaterEqual(printed,30)

if __name__=='__main__':unittest.main()

"""Add frame-accurate sequence markers to copies of the original FCP XML files."""
from pathlib import Path
import xml.etree.ElementTree as ET
import csv
notes={
 'three-bells':[(1,'Threat','Open on the caller before revealing his identity.'),(7,'Sound clue','Let the bells ring before the subtitle names them.'),(13,'Latch','Check the latch against the handle movement.'),(14,'Contradiction','Hold on the warning through the glass.')],
 'her-voice':[(1,'Loss','Establish the garlanded photograph.'),(8,'Voice message','Keep the recording continuous over the following cut.'),(10,'Reaction','Listen for the question over the close-up.'),(13,'Callback','The daughter repeats the question to her brother.')],
 'a-trace-in-salt':[(1,'Arrest','Open on the son in handcuffs.'),(5,'Flower','Read the pattern before the carving flashback.'),(10,'Count','Match ten impacts to ten prints.'),(11,'Reveal','Hold on the matching right soles.')]
}
for project,markers in notes.items():
 base=Path(project)/'edit'
 xml=next(f for f in base.glob('*.xml') if f.name!='Review.xml')
 seq=ET.parse(xml)
 root=seq.find('sequence')
 root.find('name').text=project+' | Ram Jangala | Promo review'
 cuts=list(csv.reader((base/'Cuts.csv').open(encoding='utf-8-sig')))[1:]
 clips=root.findall('./media/video/track/clipitem')
 assert len(clips)==len(cuts)
 for clip,row in zip(clips,cuts):
  assert [clip.findtext(k) for k in ('start','end')]==row[1:3]
 for path in root.iter('pathurl'):
  assert (base/path.text).exists()
 for i,title,note in markers:
  marker=ET.SubElement(root,'marker')
  for key,value in [('name',title),('comment',note),('in',cuts[i-1][1]),('out','-1')]:
   ET.SubElement(marker,key).text=value
 ET.indent(seq)
 (base/'Review.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<!DOCTYPE xmeml>\n'+ET.tostring(seq.getroot(),encoding='unicode')+'\n')

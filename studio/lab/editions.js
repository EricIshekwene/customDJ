// Reference designs use the same public composition and validation as the UI.
import {compose,compile,validate,mapping,addPart,editPart,defaults} from './project.js'
import {checkLayout} from '../catalog/fit.js'
import {verticalPanels} from '../catalog/panels.js'
import {openings} from './plate.js'
const whole=(device,side='')=>({device,section:'Whole panel',side})
const wing=(device,side)=>({device,section:['L','C'].includes(side)?'Left deck':'Right deck',side})
export const editions=[
 ['vinyl-pair','Vinyl pair','Two PLX-1000 turntables and the Seventy mixer. Switch to Play to put the records on.'],
 ['ivory','Ivory','Two Performer decks, an S11 mixer and the front and rear hardware of the Four.'],
 ['four-decks','Four decks','Two compact FLX4 wings flank two Performer decks and a Four mixer. Each deck has a dedicated transport.']
]
export function edition(db,id){
 const [key,name]=editions.find(a=>a[0]===id)||[]
 if(!key)throw Error('Choose an edition')
 const vinyl=id==='vinyl-pair',quad=id==='four-decks'
 const parts=vinyl?[whole('plx-1000','L'),whole('rane-seventy'),whole('plx-1000','R')]:
 [ ...quad?[wing('ddj-flx4','C')]:[],wing('rane-performer','L'),quad?{device:'rane-four',section:'Mixer'}:whole('djm-s11'),wing('rane-performer','R'),...quad?[wing('ddj-flx4','D')]:[] ]
 const c=compose(db,parts)
 c.name=name
 c.look={...defaults,coat:vinyl?'Satin':quad?'Brushed alloy':'Powder coat',inscription:name.toUpperCase()}
 c.finish=vinyl?'Carbon':quad?'Marine':'Ivory'
 c.size[2]=vinyl?92:88
 // A four-deck build uses independent controls instead of redirecting A/B by layer.
 if(quad)for(const p of c.extra)if(p.role.startsWith('bank.'))p.role=''
 // Fit the source connector rows together without altering jack spacing.
 const box=db.devices.get(vinyl?'rane-seventy':quad?'rane-performer':'rane-four')
 const dx=(c.size[0]-box.width)/2
 for(const p of box.parts.filter(p=>p.face!=='top')){
   addPart(c,p,p.x+dx,p.y,mapping(p,box),'','',p.z)
 }
 if(!vinyl)for(const p of c.extra){
   const q=db.lookup(p)
   if(q.type==='channel_fader'||q.type==='crossfader')editPart(c,p.uid,{paint:quad?'Ice':'Carbon'})
 }
 const b=compile(db,validate(db,c)),fit=checkLayout(b)
 if(!fit.ok)throw Error(fit.issues.find(x=>x.severity==='error').message)
 const top=openings(b)
 const unresolved=[top,...top.auxiliary,...verticalPanels(b)].flatMap(e=>e.skipped)
 if(unresolved.length)throw Error('Unresolved mounting positions '+unresolved.join(', '))
 return c
}

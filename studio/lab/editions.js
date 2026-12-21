import {joinedCase} from './rack.js'
// Reference designs use the same public composition and validation as the UI.
import {compose,compile,validate,mapping,addPart,editPart,defaults} from './project.js'
import {checkLayout} from '../catalog/fit.js'
import {verticalPanels} from '../catalog/panels.js'
import {openings} from './plate.js'
const whole=(device,side='')=>({device,section:'Whole panel',side})
const wing=(device,side)=>({device,section:['L','C'].includes(side)?'Left deck':'Right deck',side})
export const editions=[
 ['highline','Highline','Two full CDJ-3000 players surround a DJM-A7, with all three connector panels.'],
 ['afterhours','Afterhours','FLX4 decks, a DJM-450 mixer and DJM-250MK2 connections on a patterned panel.'],
 ['studio-mix','Studio Mix','Motorized Performer decks, FLX4 transport, S11 mixer and two CDJ-3000 displays.'],
 ['vinyl-pair','Vinyl pair','Two PLX-1000 turntables and the Seventy mixer. Switch to Play to put the records on.'],
 ['ivory','Ivory','Two Performer decks, an S11 mixer and the front and rear hardware of the Four.'],
 ['four-decks','Four decks','Two compact FLX4 wings flank two Performer decks and a Four mixer. Each deck has a dedicated transport.']
]
export function edition(db,id){
 const [key,name]=editions.find(a=>a[0]===id)||[]
 if(!key)throw Error('Choose an edition')
 if(id==='highline'){
   const c=joinedCase(db,[whole('cdj-3000','L'),whole('djm-a7'),whole('cdj-3000','R')])
   c.name=name
   c.finish='Pine'
   c.look={...defaults,coat:'Brushed alloy',pattern:'Diagonal',accent:'#c8f7db',scale:1.75,inscription:'HIGHLINE'}
   return c
 }
 const vinyl=id==='vinyl-pair',quad=id==='four-decks'
 const late=id==='afterhours'
 const parts=late?[wing('ddj-flx4','L'),whole('djm-450'),wing('ddj-flx4','R')]:vinyl?[whole('plx-1000','L'),whole('rane-seventy'),whole('plx-1000','R')]:
 [ ...quad?[wing('ddj-flx4','C')]:[],wing('rane-performer','L'),quad?{device:'rane-four',section:'Mixer'}:whole('djm-s11'),wing('rane-performer','R'),...quad?[wing('ddj-flx4','D')]:[] ]
 const c=compose(db,parts)
 c.name=name
 c.look={...defaults,coat:vinyl?'Satin':quad?'Brushed alloy':'Powder coat',inscription:name.toUpperCase()}
 c.finish=vinyl?'Carbon':quad?'Marine':'Ivory'
 c.size[2]=vinyl?92:88
 // A four-deck build uses independent controls instead of redirecting A/B by layer.
 if(quad)for(const p of c.extra)if(p.role.startsWith('bank.'))p.role=''
 // Fit the source connector rows together without altering jack spacing.
 if(late){
   c.finish='Carbon'
   c.look={...c.look,pattern:'Contour',accent:'#6cd1eb',scale:1.5,coat:'Satin'}
 }
 const box=db.devices.get(late?'djm-250mk2':vinyl?'rane-seventy':quad?'rane-performer':'rane-four')
 const dx=(c.size[0]-box.width)/2
 for(const p of box.parts.filter(p=>p.face!=='top')){
   // Keep the mixer connectors. Its external cable hook would need a separate bracket.
   if(late&&p.id==='rear.cord_hook')continue
   addPart(c,p,p.x+dx,p.y,mapping(p,box),'','',p.z)
 }
 if(!vinyl&&!late)for(const p of c.extra){
   const q=db.lookup(p)
   if(q.type==='channel_fader'||q.type==='crossfader')editPart(c,p.uid,{paint:quad?'Ice':'Carbon'})
 }
 if(id==='studio-mix'){
   c.finish='Carbon'
   c.look.coat='Brushed alloy'
   // Room for both tilted display carriers. Preserve the complete top and
   // browse wing as a unit, including their native elevation and orientation.
   const rise=156
   c.size[1]+=rise
   for(const p of c.extra)if(db.lookup(p).face==='top')p.y+=rise
   const player=db.devices.get('cdj-3000'),transport=db.devices.get('ddj-flx4')
   for(const side of ['L','R']){
     const deck=side==='L'?'deck_left.':'deck_right.'
     const find=k=>c.extra.find(e=>e.device==='rane-performer'&&e.part===deck+k)
     for(const [src,dst] of [['cue','cue'],['play','start_stop']]){
       const donor=transport.byId.get(deck+src)
       editPart(c,find(dst).uid,{device:donor.device,part:donor.id})
     }
     const middle=side==='L'?155:c.size[0]-155
     for(const q of player.parts.filter(p=>/^(hood|wing)\./.test(p.id))){
       addPart(c,q,q.x+middle-180.5,q.y+32,mapping(q,player,side),'display'+side,'Player display '+side)
     }
   }
 }
 const b=compile(db,validate(db,c)),fit=checkLayout(b)
 if(!fit.ok)throw Error(fit.issues.find(x=>x.severity==='error').message)
 const top=openings(b)
 const unresolved=[top,...top.auxiliary,...verticalPanels(b)].flatMap(e=>e.skipped)
 if(unresolved.length)throw Error('Unresolved mounting positions '+unresolved.join(', '))
 return c
}

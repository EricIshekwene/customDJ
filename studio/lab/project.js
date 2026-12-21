export const caseMin=Object.freeze([180,86,28])
export const patterns=['Plain','Contour','Diagonal','Orbit','Weave']
import {wallPosition} from '../catalog/walls.js'
// A recipe stores references to the actual donor and instance, never an averaged catalog mesh.
export const finishes={Original:null,Carbon:'#272930',Silver:'#afb2b7',Ivory:'#e6e2db',Marine:'#194d77',Pine:'#23584e',Wine:'#7e2636'}
export const paints={Original:null,Ice:'#f4f1ec',Carbon:'#21252b',Blue:'#458bff',Violet:'#9955ed',Red:'#ed384d',Orange:'#ff952d',Mint:'#37ddac'}
export const round=v=>Math.round(v*100)/100
export const words=s=>String(s).replaceAll('_',' ').replace(/\b\w/g,s=>s.toUpperCase()).replace(/\b(Xlr|Usb|Fx|Rca|Eq|Led|Lcd|Bpm|Dj)\b/g,s=>s.toUpperCase())
export const locationName=p=>p.face==='top'?words(p.section||p.id.split('.')[0]):words(p.face)
export const sides=['L','R','C','D']
export const prefix=k=>({L:'deck_left.',R:'deck_right.',C:'deck_c.',D:'deck_d.'})[k]
export const sideOf=role=>sides.find(k=>role?.startsWith(prefix(k)))||'L'
export const tag=k=>'ABCD'[sides.indexOf(k)]
export const bankRole=(r,banks)=>{
 if(banks?.linkMixer&&/^mixer\.(?:cue_ch|fader_ch|xf_assign_ch|ch)[12](?:_|$)/.test(r)){
   return r.replace(/ch([12])/,(_,n)=>'ch'+(sides.indexOf(banks[n==='1'?'L':'R'])+1))
 }
 const side=sideOf(r)
 return banks?.[side]&&r.startsWith(prefix(side))?prefix(banks[side])+r.substring(prefix(side).length):r
}
const deckFunctions={speed_33:'33⅓ rpm',speed_45:'45 rpm',motor:'Motor power',motor_off:'Motor stop',brake:'Brake time',brake_step:'Change brake time',start_stop:'Play / pause',cue:'Cue',pitch_fader:'Tempo',jog:'Jog',sync:'Sync',loop_on:'Loop',loop_half:'Half loop',loop_double:'Double loop',beat_jump_back:'Beat back',beat_jump_fwd:'Beat forward',range:'Range',pitch_bend_minus:'Bend −',pitch_bend_plus:'Bend +',screen:'Track screen',pads:'Pad screen'}
Object.assign(deckFunctions,{
 needle_drop:'Needle drop',
 search_back:'Seek back 1 second',search_fwd:'Seek forward 1 second',
 track_ten:'Skip ten local tracks',time_mode:'Elapsed or remaining',tap_bpm:'Tap tempo',
 track_search_back:'Previous local track',track_search_fwd:'Next local track',
 load:'Load local track',loop_in:'Loop in / halve',loop_out:'Loop out / double',beat_loop_4:'4 beat loop',beat_loop_8:'8 beat loop',
 slip:'Slip',slip_reverse:'Slip reverse',quantize:'Quantize',tempo_reset:'Tempo reset',jog_feel:'Jog weight',
 call_back:'Previous cue / loop',call_fwd:'Next cue / loop',memory:'Store cue / loop',delete_memory:'Delete memory',
 hot_cue:'Hot cue mode',beat_jump_mode:'Beat jump mode',page_back:'Previous pad page',page_fwd:'Next pad page',
})
Object.assign(deckFunctions,{sample_record:'Record step',sample_stop:'Stop pattern',sample_mute:'Mute pattern'})
for(let i=1;i<=16;i++){
 deckFunctions['sample_hit_'+i]='Trigger slice '+i
 deckFunctions['sample_step_'+i]='Sequence step '+i
}
for(let i=1;i<=8;i++)deckFunctions['pad_'+i]='Hot cue '+i
export const roles={'':'Visual only','mixer.main_level':'Master level','mixer.crossfader':'Crossfader','mixer.screen':'Mixer display'}
for(const [i,s] of sides.entries()){
 const deck=tag(s)
 roles['mixer.xf_assign_ch'+(i+1)]=deck+' · Crossfader side'
 roles['mixer.cue_ch'+(i+1)]=deck+' · Headphone cue'
 for(const [k,v] of Object.entries(deckFunctions))roles[prefix(s)+k]=deck+' · '+v
 roles['mixer.fader_ch'+(i+1)]=deck+' · Channel level'
 for(const [k,v] of Object.entries({low:'Low',mid:'Mid',high:'High',level:'Trim',fx:'Filter'}))roles['mixer.ch'+(i+1)+'_'+k]=deck+' · '+v
}
for(const side of ['L','R'])for(const next of [side,side==='L'?'C':'D','toggle']){
 roles['bank.'+side+'.'+next]=(side==='L'?'Left':'Right')+' layer · '+(next==='toggle'?'Switch decks':'Deck '+tag(next))
}
for(const [i,effect] of ['Echo','Recycler','Scale down','Reverb','Matrix','Echo out','Back spin','Flanger','Vinyl brake','Phaser','Riser','Low Cut Echo','Multi Tap','Spiral','Trans','Enigma Jet','Stretch','Slip Roll','Roll','Mobius Saw','Mobius Tri'].entries())roles['mixer.main_fx_'+(i+1)]='Effect · '+effect
for(const [i,effect] of ['Filter','Filter roll','Noise','Flanger','Space','Dub Echo','Crush','Pitch'].entries()){
 roles['mixer.chfx_sel_'+(i+1)]='Channel effect · '+effect
 if(i<4)roles['mixer.fx_assign_ch'+(i+1)]='FX assign · '+'ABCD'[i]
}
for(const [id,label] of Object.entries({fx_on:'On / off',fx_select:'Next effect',beat_left:'Shorter beat',beat_right:'Longer beat',fx_depth:'Depth',fx_parameter:'Parameter',fx_beat:'Beat time',fx_paddle_left:'Left paddle',fx_paddle_right:'Right paddle'}))roles['mixer.'+id]='FX · '+label
for(const [k,v] of Object.entries({cue_level:'Level',cue_mix:'Cue / master',cue_crossfader:'Channel blend',master_cue:'Master cue',split_cue:'Split cue'}))roles['mixer.'+k]='Headphones · '+v
roles['mixer.quantize']='Quantize all decks'
roles['mixer.fx_rotary']='Beat FX selector'
roles['mixer.fx_route']='Beat FX output'
export const continuous=r=>/^mixer\.(?:cue_(?:level|mix|crossfader)$|main_level|ch[1-4]_|crossfader|fader_ch|fx_(?:depth|parameter|beat|rotary|route)$)|pitch_fader$|\.(?:brake|jog_feel)$/.test(r)
// Push encoders keep the continuous roles for custom mappings. Only verified
// press-to-loop models also offer the loop button action.
function loopSwitch(p){
 const src=p.src||p
 return src.type==='encoder'&&/\.(?:loop|auto_?loop|beat_loop)$/.test(src.id)||
   src.device==='opus-quad'&&src.type==='knob'&&src.id.endsWith('.beat_loop')
}
export function validRoles(p){
 const src=p.src||p
 const browse=src.device==='denon-dj-lc6000-prime'&&src.id==='screen_panel.browse'||src.device==='numark-ndx500'&&src.id==='media.track'||['sc6000m-prime','sc5000-prime'].includes(src.device)&&src.id==='screen_panel.browse'
 const allowed=r=>!r||r.endsWith('.needle_drop')&&p.type==='touch_strip'||browse&&/\.(load|track_ten)$/.test(r)||r.endsWith('.loop_on')&&loopSwitch(p)||r.endsWith('.motor')&&/knob|switch/.test(p.type)||(/jog_wheel|^jog$|turntable_platter|^platter$/.test(p.type)?r.endsWith('.jog'):
 /display|screen/.test(p.type)?/screen$|\.pads$/.test(r):
 /fader|knob|encoder|rotary|touch_strip|joystick/.test(p.type)?continuous(r):
 /button|pad|switch|lever|key|paddle/.test(p.type)?!continuous(r)&&!/(needle_drop|jog|screen|\.pads)$/.test(r):false)
 return Object.entries(roles).filter(([r])=>allowed(r))
}
// The first headphone bus is routable. Preserve secondary headphone
// controls and non-channel cue sources as independent visual components.
export function monitorRole(k,t,d){
 if(/^(?:phones_b|phones2)\./.test(k))return ''
 if(d.id==='xone-96'&&k==='monitor.level')return 'mixer.cue_level'
 if(t==='button'){
   // Seventy-Two MKII User Guide v1.4 p6, top-panel item 28 is PFL.
   if(d.id==='rane-seventy-two-mkii'&&/^deck[12]\.cue$/.test(k))return 'mixer.cue_ch'+k[4]
   if(d.id==='reloop-mixtour-pro'&&/^fx_(?:left|right)\.cfx$/.test(k))return 'mixer.cue_ch'+(k.includes('left')?1:2)
   if(/^mixer\.pfl_[1-4]$/.test(k))return 'mixer.cue_ch'+k.at(-1)
 }
 if(/knob|encoder|rotary/.test(t)){
   if(/^(?:cue\.mix|hp\.(?:mixing|cue_mix)|(?:headphones|phones_a)\.(?:mix|cue_master)|monitor\.cue_mst|deck_left\.headphone_mix|(?:right|front|mixer)\.(?:cue_mix|hp_mix|phones_mix|hp_mixing)|mixer\.cue_knob_2)$/.test(k)||d.id==='roland-dj-808'&&k==='front.mixing')return 'mixer.cue_mix'
   if(/^(?:(?:headphones|hp|phones_a|cue)\.(?:level|gain)|deck_left\.headphone_volume|(?:left|right|front|mixer)\.(?:cue_level|cue_gain|cue_vol|headphones?_level|hp_level|phones_level|phones_vol|cue_knob_1|headphones))$/.test(k)||d.id==='roland-dj-808'&&k==='front.volume')return 'mixer.cue_level'
 }
 if(t.includes('fader')&&/^(?:mixer\.(?:hp_)?cue_fader|headphones\.cue_fader|cue\.slider)$/.test(k))return 'mixer.cue_crossfader'
 if(!/switch|button/.test(t))return ''
 if(/^(?:cue\.split|(?:mixer|front|monitor|hp|phones_a)\.(?:mono_split|split_cue|cue_split|hp_split|mono_split_stereo))$/.test(k))return 'mixer.split_cue'
 if(/^(?:(?:mixer|fx)\.(?:master_cue|cue_master)|master\.cue(?:_a)?)$/.test(k))return 'mixer.master_cue'
 const cue=/^(?:mixer\.)?(?:ch_?|channel_)([1-4a-d])\.cue(?:_a)?$/.exec(k)||/^(?:mixer|headphones)\.(?:hp_)?cue_(?:ch)?([1-4a-d])$/.exec(k)
 if(!cue||d.id==='xone-96'&&/[ab]/.test(cue[1]))return ''
 return 'mixer.cue_ch'+(Number(cue[1])||'abcd'.indexOf(cue[1])+1)
}
export function mapping(p,d,forced){
 const k=p.id.toLowerCase().replace(/-/g,'_'),tail=k.split('.').at(-1),t=p.type
 // The two outer channels still need their own audio buses.
 if(/^(?:djm-v10(?:-lf)?|playdifferently-model-1)$/.test(d.id)&&/^(?:mixer\.)?(?:ch|xf_assign_ch|fader_ch|cue_ch|fx_assign_ch)[56](?:_|$)/.test(k))return ''
 const explicit=k.match(/(?:^|\.)(?:deck|channel|rear)[_.]?(right|left|[ab12])(?:\.|_|$)/)?.[1]
 const single=['player','turntable'].includes(d.kind)
 const side=forced||(single?'L':explicit?['right','b','2'].includes(explicit)?'R':'L':p.x>d.width*.5?'R':'L')
 const use=prefix(side)
 if((k==='front.brake'&&d.id==='plx-crss12')||k==='motor.brake')return prefix(forced||'L')+(k==='motor.brake'?'brake':'brake_step')
 if(/^(?:deck(?:_left|_right)?\.speed_|transport\.rpm_)(33|45)$/.test(k))return use+'speed_'+k.slice(-2)
 if(d.id==='denon-dj-lc6000-prime'){
   const role={'screen_panel.needle':'needle_drop','screen_panel.browse':'load',
     'deck.censor':'slip_reverse','deck.param_left':'page_back','deck.param_right':'page_fwd',
     'deck.track_skip_back':'track_search_back','deck.track_skip_fwd':'track_search_fwd'}[k]
   if(role)return use+role
 }
 if(d.id==='denon-dj-prime-4'){
   if(k==='mixer.load_left'||k==='mixer.load_right')return use+'load'
   if(tail==='track_skip_back'||tail==='track_skip_fwd')return use+tail.replace('skip','search')
   if(tail==='censor')return use+'slip_reverse'
   if(tail==='param_left'||tail==='param_right')return use+(tail==='param_left'?'page_back':'page_fwd')
   if(tail==='pad_mode_hot_cue')return use+'hot_cue'
 }
 if(d.id==='numark-ndx500'){
   const role={'media.track':'track_ten','mode.time':'time_mode','deck.tap':'tap_bpm','deck.reverse':'slip_reverse'}[k]
   if(role)return use+role
 }
 if(d.id==='djs-1000'){
   if(k.startsWith('pads.'))return use+'sample_hit_'+tail
   if(k.startsWith('steps.'))return use+'sample_step_'+tail
   const deck={'hood.display':'screen','hood.sampling':'load','transport.play':'start_stop',
     'transport.stop':'sample_stop','transport.rec':'sample_record','mode.mute':'sample_mute',
     'tempo.fader':'pitch_fader','tempo.range':'range','tempo.reset':'tempo_reset','tempo.sync':'sync',
     'tempo.nudge_plus':'pitch_bend_plus','tempo.nudge_minus':'pitch_bend_minus'}[k]
   if(deck)return use+deck
   return {'fx.depth':'mixer.fx_depth','fx.on':'mixer.fx_on','hood.fx':'mixer.fx_select','front.level':'mixer.cue_level'}[k]||''
 }
 if(['sc6000m-prime','sc5000-prime'].includes(d.id)){
   if(k==='screen_panel.browse')return use+'load'
   if(k==='deck.track_skip_back'||k==='deck.track_skip_fwd')return use+tail.replace('skip','search')
   if(k==='deck.stop_time'&&d.id==='sc6000m-prime')return use+'brake'
   if(k==='deck.wheel_adjust'&&d.id==='sc5000-prime')return use+'jog_feel'
   if(k==='deck.censor')return use+'slip_reverse'
   if(/^deck\.param_(left|right)$/.test(k))return use+(tail==='param_left'?'page_back':'page_fwd')
 }
 if(k==='deck.motor_off')return use+'motor_off'
 if(k==='transport.motor'||k==='deck.motor'||k==='deck.power'&&d.kind==='turntable')return use+'motor'
 const xf=k.match(/^(?:(?:front|mixer)\.xf_assign_(?:ch)?([1-4])|(?:mixer\.)?ch([1-4])\.xf_assign)$/)
 if(xf&&t==='switch')return 'mixer.xf_assign_ch'+(xf[1]||xf[2])
 const monitor=monitorRole(k,t,d)
 if(monitor)return monitor
 if(t==='knob'&&(/^(?:right\.master_vol|left\.master_level|deck_right\.master_gain)$/.test(k)||d.id==='reloop-mixon-8-pro'&&k==='mixer.volume'))return 'mixer.main_level'
 if(p.face!=='top'||/^(?:trs|bt|midi|link|vt)\.|^mixer\.trs_|hp_cue|headphone/.test(k))return ''
 if(/jog_wheel|^jog$|turntable_platter|^platter$/.test(t))return use+'jog'
 if(loopSwitch(p))return use+'loop_on'
 if(d.id==='ddj-flx10'){
   if(k==='fx.beat_fx_select')return 'mixer.fx_rotary'
   if(k==='fx.beat_fx_ch')return 'mixer.fx_route'
 }
 if(['cdj-3000x','cdj-2000nxs2','xdj-1000mk2','xdj-700'].includes(d.id)&&/^transport\.(track_)?search_(back|fwd)$/.test(k))return use+tail
 if(d.id==='cdj-3000x'||['cdj-2000nxs2','xdj-1000mk2'].includes(d.id)){
   if(['cdj-2000nxs2','xdj-1000mk2'].includes(d.id)){
     if(k==='hood.quantize')return use+'quantize'
     if(k==='right.jog_adjust')return use+'jog_feel'
   }
   const action={'right.vinyl_speed':'brake','right.cue_loop_call_back':'call_back','right.cue_loop_call_fwd':'call_fwd',
     'right.memory':'memory','right.delete':'delete_memory','right.tempo_reset':'tempo_reset','transport.direction':'slip_reverse'}[k]
   if(action)return use+action
 }
 if(t==='knob'&&tail==='jog_feel')return use+'jog_feel'
 if(t==='button'){
   if(['rane-performer','rane-four','djm-s11'].includes(d.id)&&explicit){
     if(tail==='param_left'||tail==='param_right')return use+(tail==='param_left'?'page_back':'page_fwd')
     if(tail==='mode_hot_cue'||tail==='pad_mode_1')return use+'hot_cue'
     if(tail==='censor')return use+'slip_reverse'
   }
   if((explicit&&tail==='load')||(['cdj-3000','cdj-3000x','cdj-2000nxs2','xdj-1000mk2'].includes(d.id)&&k==='hood.browse'))return use+'load'
   if(k==='screen.deck_quantize')return 'mixer.quantize'
   if(k==='loop.in'||k==='loop.out')return use+'loop_'+tail
   if(k==='loop.beat4'||k==='loop.beat8')return use+'beat_loop_'+tail.at(-1)
   if(k==='media.slip'||k==='media.quantize')return use+tail
   if(/^deck(?:_left|_right)?\./.test(k)){
     if(d.id==='rane-system-one'&&/^loop_(in|out)$/.test(tail))return use+(tail==='loop_in'?'loop_half':'loop_double')
     if(tail==='slip_rev')return use+'slip_reverse'
     if(tail==='in_cue')return use+'loop_in'
     if(tail==='out')return use+'loop_out'
     if(tail==='loop_cutter')return use+'beat_loop_4'
     if(tail==='delete')return use+'delete_memory'
     if(tail==='call_prev'||tail==='call_next')return use+(tail==='call_prev'?'call_back':'call_fwd')
     if(tail==='beat_jump'&&d.id==='ddj-grv6')return use+'beat_jump_mode'
     if(/^(?:loop_in|loop_out|beat_loop_[48]|slip|slip_reverse|quantize|tempo_reset|call_back|call_fwd|memory|hot_cue|beat_jump_mode|page_back|page_fwd)$/.test(tail))return use+tail
   }
 }
 if(/display|screen/.test(t)){
   if(/pad/.test(k))return use+'pads'
   if(/fx/.test(k)||d.id==='djm-s11'&&k==='mixer.touch_screen'||d.id==='reloop-elite'&&tail==='oled'||d.id==='rane-seventy'&&k==='display')return 'mixer.screen'
   // A central display has no left/right hardware assignment. Avoid letting
   // sub-mm measurement noise select the displayed software deck.
   return !forced&&!explicit&&Math.abs(p.x-d.width/2)<3?'deck_left.screen':use+'screen'
 }
 if(d.id==='rane-four'&&k==='mixer.main_fx_4')return 'mixer.main_fx_11'
 // Four User Guide v1.3 p33 confirms FX 3 defaults to Scale DN.
 if(roles[k]&&validRoles(p).some(([r])=>r===k)&&k.startsWith('mixer.'))return k
 if(t==='paddle_lever'&&/fx|lever|lock_fx/.test(k)&&!/(3|4)$/.test(k)){
   const left=/_1$|left|^deck1\.|^channel_1\./.test(k)
   return 'mixer.fx_paddle_'+(left?'left':'right')
 }
 if(/knob|encoder|joystick/.test(t)){
   if(tail==='stop_time'&&['rane-performer','rane-one','rane-one-mkii','rane-system-one','ddj-rev7'].includes(d.id))return use+'brake'
   if(d.id==='mixstream-pro-plus'&&/^deck_(left|right)\.filter$/.test(k))return 'mixer.ch'+(k.includes('left')?1:2)+'_fx'
   const sweep=k.match(/^(?:mixer\.)?ch([1-4])\.sweep_fx$/)||k.match(/^mixer\.sweep_fx_([12])$/)
   if(sweep&&d.id!=='x1850-prime')return 'mixer.ch'+sweep[1]+'_fx'
   if(/^(?:mixer\.(?:fx_wet_dry|fx_level_depth|bpm_fx_amount)|fx\.(?:wet_dry|dry_wet|amount|mix))$/.test(k)||d.id==='reloop-buddy'&&k==='mixer.fx_param')return 'mixer.fx_depth'
   if(d.id==='rane-seventy'&&k==='fx.time')return 'mixer.fx_parameter'
   if(/^(?:mixer\.(?:fx_time|fx_beats|beat|bpm_fx_time_param)|fx\.(?:time|beat|time_param|time_parameter))$/.test(k))return 'mixer.fx_beat'
   if(!/^deck/.test(k)&&/^(?:level_depth|fx_level|fx_depth)$/.test(tail))return 'mixer.fx_depth'
   if(tail==='fx_joystick'||k==='beat_fx.time')return 'mixer.fx_beat'
 }
 if(t==='button'){
   if(/^(?:mixer\.(?:fx_on_off|bpm_fx_on)|fx\.(?:on|bpm_fx_on))$/.test(k))return 'mixer.fx_on'
   if(k==='fx.beat_fx_select')return 'mixer.fx_select'
   if(/^(?:mixer\.(?:fx_minus|beat_down|fx_beat_left)|fx\.beat_left)$/.test(k))return 'mixer.beat_left'
   if(/^(?:mixer\.(?:fx_plus|beat_up|fx_beat_right)|fx\.beat_right)$/.test(k))return 'mixer.beat_right'
   if(/^fx\.(?:ch_select_ch|assign_)[1-4]$/.test(k))return 'mixer.fx_assign_ch'+k.at(-1)
   if(k==='mixer.sweep_fx_filter'||k==='mixer.chfx_filter'||k==='mixer.filter'&&d.id.startsWith('traktor'))return 'mixer.chfx_sel_1'
   if(k==='mixer.sweep_fx_noise')return 'mixer.chfx_sel_3'
   if(d.id==='rane-one-mkii'&&/^mixer\.fx_[1-6]$/.test(k))return 'mixer.main_fx_'+k.at(-1)
   // Bind named software and beat effects only. A similarly named color,
   // mic or send effect acts on a different signal path.
   const mainFx={echo:1,reverb:4,flanger:8,phaser:10}
   const named=k.match(/^(?:mixer\.fx_|fx\.)(echo|reverb|flanger|phaser)$/)?.[1]
   if(named)return 'mixer.main_fx_'+mainFx[named]
   if(d.id==='numark-scratch'&&/^fx\.select_[1-6]$/.test(k)||d.id==='ddj-rev7'&&/^mixer\.fx_select_[a-c]_[12]$/.test(k)){
     const label=p.name.toLowerCase().match(/select:? (echo|flanger|reverb|phaser)\b/)?.[1]
     if(label)return 'mixer.main_fx_'+mainFx[label]
   }
   if(/^(beat_fx|fx)\.on_off$/.test(k))return 'mixer.fx_on'
   if(/^(?:beat_fx\.)?beat_(left|right)$|^fx\.beat_(back|fwd)$/.test(k))return 'mixer.beat_'+(/back|left/.test(k)?'left':'right')
   if(k==='mixer.scfx_space'||k==='scfx.space')return 'mixer.chfx_sel_5'
   if(/^(?:mixer\.scfx_(?:decho|dub_echo)|scfx\.(?:dub|dub_echo))$/.test(k))return 'mixer.chfx_sel_6'
   if(k==='mixer.scfx_crush'||k==='scfx.crush')return 'mixer.chfx_sel_7'
   if(k==='mixer.scfx_pitch'||k==='scfx.pitch')return 'mixer.chfx_sel_8'
   if(k==='mixer.scfx_noise'||k==='scfx.noise')return 'mixer.chfx_sel_3'
   if(k==='mixer.scfx_filter'||k==='scfx.filter')return 'mixer.chfx_sel_1'
   if(/^beat_fx\.ch_select_[1-4]$/.test(k))return 'mixer.fx_assign_ch'+k.at(-1)
   const fx=tail.match(/^fx_select_([1-6])$/)
   if(fx){
     if(/SOFTWARE FX/.test(p.name))return 'mixer.main_fx_'+fx[1]
     const index=['BACK SPIN','FLANGER','VINYL BRAKE','PHASER','RISER'].findIndex(name=>p.name.includes('SELECT '+name))
     if(index!==-1)return 'mixer.main_fx_'+(index+7)
     if(/SELECT ECHO/.test(p.name))return 'mixer.main_fx_1'
     if(/SELECT REVERB/.test(p.name))return 'mixer.main_fx_4'
     return ''
   }
 }
 if(t==='crossfader'||/cross_fader|crossfader/.test(tail)&&t.includes('fader'))return 'mixer.crossfader'
 if(t==='pitch_fader'||t==='tempo_fader'||t==='fader'&&tail==='tempo')return use+'pitch_fader'
 const numeric=k.match(/(?:channel|ch|deck)_?([1-4])(?:\b|_)/)?.[1]||tail.match(/_([1-4])$/)?.[1]
 const letter=d.id.startsWith('traktor')&&(k.match(/ch_([a-d])\./)?.[1]||tail.match(/_([a-d])$/)?.[1])
 const number=numeric||(letter?'abcd'.indexOf(letter)+1:null)||(/channel_(?:left|right)/.test(k)?(side==='R'?2:1):null)
 if(t==='channel_fader'||t==='fader'&&number){
   if(d.id==='xone-96'&&k.startsWith('ch_'))return ''
   return 'mixer.fader_ch'+(number||(side==='R'?2:1))
 }
 if(/knob|encoder/.test(t)){
  if(/^(main|master)(_vol(ume)?|_level|_out)?$/.test(tail)||/^master\.level1?$/.test(k))return 'mixer.main_level'
  if(/mic|monitor|booth|headphone|sampler|sweep_fx|fx_depth|lo_mid/.test(k)||!number)return ''
  const v=/mid/.test(tail)?'mid':/low|bass|(?:^|_)lo(?:_|$)/.test(tail)?'low':/high|treble|(?:^|_)hi(?:_|$)/.test(tail)?'high':/trim|gain|level/.test(tail)?'level':/fx|filter|color|lp_hp/.test(tail)?'fx':''
  return v?'mixer.ch'+number+'_'+v:''
 }
 if(!/button|pad|switch|lever|key/.test(t))return ''
 if(tail==='cue'&&!/^(deck|transport)/.test(k))return ''
 if(d.id==='sc6000-prime'&&k==='deck.loop')return '' // pad mode
 if(['prime-4-plus','denon-dj-prime-4'].includes(d.id)&&/^deck_(left|right)\.deck_(upper|lower)$/.test(k)&&['L','R'].includes(side)){
   const dest=tail==='deck_upper'?side:side==='L'?'C':'D'
   return 'bank.'+side+'.'+dest
 }
 const layer=tail.match(/^deck_(?:layer_)([ab])$/)?.[1]
 if(layer&&['L','R'].includes(side))return 'bank.'+side+'.'+(layer==='a'?side:side==='L'?'C':'D')
 const select=tail.match(/^deck(?:_select)?_?([1-4a-d])$/)?.[1]
 if(select&&!k.startsWith('strip.')){
   const dest=sides[/[a-d]/.test(select)?'abcd'.indexOf(select):Number(select)-1]
   return 'bank.'+(['L','C'].includes(dest)?'L':'R')+'.'+dest
 }
 if(/^(deck_select|layer)$/.test(tail)&&['L','R'].includes(side))return 'bank.'+side+'.toggle'
 const dual=tail.match(/^pad([1-8])_([12])$/),numark=tail.match(/^pad_([12])_([1-8])$/)
 if(dual||numark)return prefix(forced||((dual?.[2]??numark[1])==='1'?'L':'R'))+'pad_'+(dual?.[1]??numark[2])
 // Mixtour Pro manual p5. In Split, each vertical column addresses
 // the first four cues of its own deck. A forced single deck gets all eight.
 if(d.id==='reloop-mixtour-pro'&&!forced&&/^pads\.pad[1-8]$/.test(k))return use+'pad_'+Math.ceil(Number(k.at(-1))/2)
 if(/^pad_[a-h]$/.test(tail)&&d.id==='omnis-duo')return use+'pad_'+(tail.charCodeAt(tail.length-1)-96)
 if(/^hot_?cue_[a-h]$/.test(tail))return use+'pad_'+(tail.charCodeAt(tail.length-1)-96)
 if(roles[p.id]&&k.startsWith('deck_'))return forced?p.id.replace(/^deck_(left|right)\./,use):p.id
 const pad=tail.match(/^(?:pad|hot_?cue)_?0?([1-8])$/)
 if(pad)return use+'pad_'+pad[1]
 if(k.startsWith('hotcue.')&&/^[a-h]$/.test(tail))return use+'pad_'+(tail.charCodeAt(0)-96)
 if(/^play(_pause)?$|^start(_stop)?$|^playpause$/.test(tail))return use+'start_stop'
 if(/^(beat_)?sync$/.test(tail))return use+'sync'
 if(/^cue(_button)?$/.test(tail))return use+'cue'
 if(/^(auto_loop|beat_loop|loop_on|loop_on_off|reloop|reloop_exit|four_beat|loop)$/.test(tail))return use+'loop_on'
 if(tail==='tempo_range'||k==='pitch.range_x2')return use+'range'
 if(d.id==='djcontrol-inpulse-200-mk2'&&/^(half|double)$/.test(tail))return use+'loop_'+tail
 if(tail==='pitch_bend_down'||tail==='bend_minus')return use+'pitch_bend_minus'
 if(tail==='pitch_bend_up'||tail==='bend_plus')return use+'pitch_bend_plus'
 if(k.startsWith('beatjump.'))return use+'beat_jump_'+(tail==='back'?'back':'fwd')
 if(['beat_jump_back','beat_jump_fwd','loop_half','loop_double','pitch_bend_minus','pitch_bend_plus','range'].includes(tail))return use+tail
 return ''
}
export const coats=['Original','Powder coat','Brushed alloy','Satin','Gloss']
export const environments=['Studio','Daylight','Booth','Blackout']
export const defaults={refined:false,coat:'Original',light:'Studio',inscription:''}
export const recipe=(base='rane-performer',name='')=>({version:3,base,name,finish:'Original',size:[780,390,70],edits:{},extra:[]})
export const ref=p=>({device:p.device,part:p.id})
export function indexCatalog(c){
 const devices=new Map(c.devices.map(d=>[d.id,{...d,byId:new Map(d.parts.map(p=>[p.id,p]))}]))
 const lookup=r=>devices.get(r?.device)?.byId.get(r.part)
 const templates=[]
 const seen=new Set()
 for(const d of devices.values())for(const p of d.parts){
  const key=d.id+'/'+(p.template||p.id)+'/'+p.face
  if(!seen.has(key)){seen.add(key);templates.push(p)}
 }
 return {devices,lookup,templates}
}
export function compile(db,c){
 const d=c.base==='custom'?{id:'custom',name:'Custom panel',kind:'custom',width:c.size[0],depth:c.size[1],height:c.size[2],parts:[]}:db.devices.get(c.base)
 if(!d)throw Error('Unknown preset')
 const parts=[]
 function place(uid,original,basis,extra){
  const mod=c.edits[uid]||{}
  if(mod.removed)return
  const src=mod.device?db.lookup(mod):original
  if(!src)throw Error('Unknown component')
  const x=mod.x??basis.x,y=mod.y??basis.y,z=mod.z??basis.z??0
  const placement=original.face==='top'?{x,y,z:0}:wallPosition(d,original.face,isSide(original)?y:x,z)
  if(!extra&&['front','rear'].includes(original.face))placement.y=original.y
  const role=mod.role??basis.role??mapping(original,db.devices.get(original.device))
  parts.push({...src,id:uid,...placement,face:original.face,section:basis.section||original.section,
    original,src,role,extra,caption:mod.caption||'',paint:mod.paint||'Original',moved:x!==basis.x||y!==basis.y||z!==(basis.z??0),swapped:original!==src,
    group:basis.group||'',groupName:basis.groupName||''})
 }
 for(const p of d.parts)place(p.id,p,p,false)
 for(const e of c.extra)place(e.uid,db.lookup(e),e,true)
 return {...d,parts,look:c.look||defaults,finish:c.finish,title:c.name||d.name,custom:d.id==='custom',rebuilt:d.id==='custom'||parts.some(p=>p.face==='top'&&(p.moved||p.extra||p.swapped&&(p.w!==p.original.w||p.d!==p.original.d||p.travel!==p.original.travel||p.shape!==p.original.shape)))||d.parts.some(p=>p.face==='top'&&c.edits[p.id]?.removed)}
}
export function validate(db,c){
 const bad=()=>{throw Error('This file is not a supported CustomDJ V3 design.')}
 if(!c||c.version!==3||typeof c.name!=='string'||c.name.length>80||!Object.hasOwn(finishes,c.finish)||!Array.isArray(c.size)||c.size.length!==3||!Array.isArray(c.extra)||c.extra.length>400||!c.edits||Object.getPrototypeOf(c.edits)!==Object.prototype)bad()
 if(!c.size.every((v,i)=>Number.isFinite(v)&&v>=caseMin[i]&&v<=[1800,850,185][i]))bad()
 const d=db.devices.get(c.base)
 if(!d&&c.base!=='custom')bad()
 if(c.look!==undefined&&(!c.look||c.look.refined!==undefined&&typeof c.look.refined!=='boolean'||!coats.includes(c.look.coat)||!environments.includes(c.look.light)||typeof c.look.inscription!=='string'||c.look.inscription.length>36||(c.look.pattern!==undefined&&(!patterns.includes(c.look.pattern)||c.base!=='custom'&&c.look.pattern!=='Plain'))||
   (c.look.accent!==undefined&&(typeof c.look.accent!=='string'||!/^#[0-9a-f]{6}$/i.test(c.look.accent)))||
   (c.look.scale!==undefined&&(!Number.isFinite(c.look.scale)||c.look.scale<.5||c.look.scale>3))||
   Object.keys(c.look).some(k=>!Object.hasOwn(defaults,k)&&!['pattern','accent','scale'].includes(k))))bad()
 const used=new Set(d?.byId.keys()||[])
 const pos=v=>Number.isFinite(v)&&Math.abs(v)<=2500
 for(const e of c.extra){
  if(!e||typeof e.uid!=='string'||typeof e.device!=='string'||typeof e.part!=='string'||typeof e.role!=='string'||!/^new[0-9]{1,7}$/.test(e.uid)||used.has(e.uid)||!db.lookup(e)||db.lookup(e).face!=='top'&&(c.base!=='custom'||!pos(e.z))||e.z!==undefined&&!pos(e.z)||!pos(e.x)||!pos(e.y)||!Object.hasOwn(roles,e.role)||!['group','groupName','section'].every(k=>e[k]==null||typeof e[k]==='string'&&e[k].length<=120))bad()
  if(Object.keys(e).some(k=>!['uid','device','part','x','y','z','role','section','group','groupName'].includes(k)))bad()
  used.add(e.uid)
 }
 for(const [id,v] of Object.entries(c.edits)){
  if(!used.has(id)||!v||Object.getPrototypeOf(v)!==Object.prototype||Object.keys(v).some(k=>!['x','y','z','device','part','paint','role','removed','caption'].includes(k)))bad()
  if(v.caption!==undefined&&(typeof v.caption!=='string'||v.caption.length>28))bad()
  if(v.role!==undefined&&(typeof v.role!=='string'||!Object.hasOwn(roles,v.role))||v.paint!==undefined&&!Object.hasOwn(paints,v.paint)||v.x!==undefined&&!pos(v.x)||v.y!==undefined&&!pos(v.y)||v.z!==undefined&&!pos(v.z)||v.removed!==undefined&&typeof v.removed!=='boolean')bad()
  if(('device'in v||'part'in v)&&!db.lookup(v))bad()
 }
 const out=compile(db,c)
 for(const p of out.parts){
  if((p.face!=='top'&&!out.custom&&p.moved)||p.src.face!==p.original.face||p.src.type!==p.original.type||!validRoles(p.src).some(([r])=>r===p.role)&&p.role!==mapping(p.original,db.devices.get(p.original.device)))bad()
 }
 return structuredClone({version:3,base:c.base,name:c.name,finish:c.finish,size:c.size,edits:c.edits,extra:c.extra,...(c.look?{look:c.look}:{})})
}
export function editPart(c,id,patch){
 c.edits[id]={...c.edits[id],...patch}
 for(const k of Object.keys(c.edits[id]))if(c.edits[id][k]===undefined)delete c.edits[id][k]
 if(!Object.keys(c.edits[id]).length)delete c.edits[id]
}
export const isSide=p=>['left','right'].includes(p.face)
export const uv=p=>[isSide(p)?p.y:p.x,p.face==='top'?p.y:-p.z]
export function panelPosition(d,p,u,v){
 return p.face==='top'?{x:u,y:v}:wallPosition(d,p.face,u,-v)
}
export function addPart(c,p,x,y,role,group='',groupName='',z=p.z){
 const uid='new'+(1+Math.max(0,...c.extra.map(e=>Number(e.uid.slice(3)))))
 c.extra.push({uid,...ref(p),x:round(x),y:round(y),role,group,groupName,...(p.face==='top'?{}:{z:round(z)})})
 return uid
}
export function removePart(c,p){
 if(!p.extra)return editPart(c,p.id,{removed:true})
 delete c.edits[p.id]
 c.extra=c.extra.filter(e=>e.uid!==p.id)
}
export const extent=p=>({w:p.w+(p.axis==='x'?p.travel||0:0),d:p.d+(p.axis==='y'?p.travel||0:0)})
export function box(parts){
 const x=Math.min(...parts.map(p=>p.x-extent(p).w/2)),y=Math.min(...parts.map(p=>p.y-extent(p).d/2))
 return {x,y,w:Math.max(...parts.map(p=>p.x+extent(p).w/2))-x,d:Math.max(...parts.map(p=>p.y+extent(p).d/2))-y}
}
export function freeSpot(build,p){
 const {w,d}=extent(p),all=build.parts.filter(q=>q.face==='top').map(q=>({...extent(q),x:q.x,y:q.y}))
 for(const margin of [6,1]){
  for(let y=d/2+margin;y<=build.depth-d/2-margin;y+=4)
   for(let x=w/2+margin;x<=build.width-w/2-margin;x+=4)
    if(!all.some(a=>Math.abs(a.x-x)<(a.w+w)/2+margin&&Math.abs(a.y-y)<(a.d+d)/2+margin))return {x,y}
 }
 return null
}
export function groups(d){
 const top=d.parts.filter(p=>p.face==='top')
 const left=top.filter(p=>/^deck[._ ]?(left|l|1|a)(\b|_|\.)/i.test(p.section||p.id))
 const right=top.filter(p=>/^deck[._ ]?(right|r|2|b)(\b|_|\.)/i.test(p.section||p.id))
 const middle=top.filter(p=>!left.includes(p)&&!right.includes(p))
 const pads=top.filter(p=>/performance_pad/.test(p.type))
 const faders=top.filter(p=>/^channel_fader$|^crossfader$/.test(p.type))
 const options={'Whole panel':top,'Left deck':left,'Mixer':left.length&&right.length?middle:[],'Right deck':right,'Pad bank':pads.filter(p=>p.x<d.width/2),'Fader bank':faders}
 if(['sc6000m-prime','sc5000-prime'].includes(d.id)){
   options['Pad bank']=pads
   options['Display and browse controls']=top.filter(p=>p.section==='screen_panel')
   options[d.id==='sc6000m-prime'?'Motorized deck':'Jog deck']=top.filter(p=>p.section==='deck')
 }
 if(d.id==='denon-dj-lc6000-prime'){
   options['Pad bank']=pads
   options['Needle drop and browse']=top.filter(p=>p.section==='screen_panel')
   options['Capacitive deck']=top.filter(p=>p.section==='deck')
 }
 if(['cdj-3000','cdj-3000x','cdj-2000nxs2','djs-1000','xdj-1000mk2','xdj-700'].includes(d.id))options['Display and browse controls']=top.filter(p=>/^(hood|wing)\./.test(p.id))
 for(let i=1;i<=4;i++){
   const strip=top.filter(p=>{
     const r=mapping(p,d)
     return r==='mixer.fader_ch'+i||r.startsWith('mixer.ch'+i+'_')||p.id.endsWith('ch'+i+'_meter')
   })
   if(strip.length>=3)options['Channel '+i]=strip
 }
 for(const [i,s] of ['L','R'].entries()){
   const tests=top.map(p=>[p,mapping(p,d)]).filter(([,r])=>r.startsWith(prefix(s)))
   const word=i?'Right ':'Left '
   options[word+'transport']=tests.filter(([,r])=>/\.(?:start_stop|cue|sync)$/.test(r)).map(([p])=>p)
   options[word+'hot cues']=tests.filter(([,r])=>/\.pad_/.test(r)).map(([p])=>p)
 }
 return Object.entries(options).filter(([,a])=>a.length>=2)
}
export function compose(db,slots){
 const sections=slots.map(({device,section,side})=>{
  const d=db.devices.get(device)
  const parts=groups(d).find(([name])=>name===section)?.[1]
  if(!parts)throw Error('No such section')
  const bounds=box(parts)
  return {d,parts,section,side,bounds,width:Math.ceil(bounds.w+20)}
 })
 const c=recipe('custom','Custom build')
 c.size=[Math.max(180,sections.reduce((a,s)=>a+s.width,0)+12),Math.max(caseMin[1],...sections.map(s=>Math.ceil(s.bounds.d+30))),78]
 if(c.size[0]>1800||c.size[1]>850)throw Error('Choose smaller sections to stay within 1,800 × 850 mm.')
 let x=6
 sections.forEach(({d,parts,section,side,bounds,width},i)=>{
  const top=(c.size[1]-bounds.d)/2
  for(const p of parts){
    let role=mapping(p,d,side)
    if(side&&section.startsWith('Channel '))role=role.replace(/ch[1-4]/,'ch'+(sides.indexOf(side)+1))
    addPart(c,p,x+10+p.x-bounds.x,top+p.y-bounds.y,role,'s'+i,d.name+' · '+section)
  }
  x+=width
 })
 if(c.extra.length>400)throw Error('Choose fewer than 401 controls.')
 return c
}

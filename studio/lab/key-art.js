// A molded symbol is part of the cap. Never cover it with a second legend.
const key=s=>String(s??'').toUpperCase().replace(/[\s._\-]/g,'')
export function capFits(part,caption,role=''){
  if(part.padNumber){
    const n=/[._]pad_?(\d+)$/.exec(role)||/^(?:PAD|HOTCUE)?(\d+)$/.exec(key(caption))
    if(!n||Number(n[1])!==part.padNumber)return false
  }
  if(part.guideSymbol&&!/^(?:BEATMATCH)?GUIDE$/.test(key(caption)))return false
  if(!part.capArtwork&&!part.capText)return true
  const art=key(part.capText||part.capArtwork),label=key(caption)
  if(art===label)return true
  if(/^(PLAYPAUSE|▶\/II|▶Ⅱ|▶❚❚|PLAY\/PAUSE)$/.test(art))
    return /^(PLAY|START|START\/STOP|PLAY\/PAUSE|▶\/II)$/.test(label)&&(!role||role.endsWith('.start_stop'))
  if(art==='HEADPHONES'&&label==='CUE')return role.startsWith('mixer.cue_ch')
  return false
}

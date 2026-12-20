// The stills are derived from exactly the same generated PCM the browser loads.
import { DeckEngine } from '../web/audio.js'
const { tracks } = new DeckEngine()
const out = Object.values(tracks).map(({name,bpm,key,duration,peaks}) => ({
  name,bpm,key,duration,peaks:Array.from(peaks),
}))
process.stdout.write(JSON.stringify(out))

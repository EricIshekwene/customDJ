// Deterministic audio clock for state and routing tests. No samples are played.
const param = () => ({
  value: 0,
  setValueAtTime(v) {
    this.value = v
  },
  setTargetAtTime(v) {
    this.value = v
  },
  cancelScheduledValues() {},
  linearRampToValueAtTime(v) {
    this.value = v
  },
})
const connected = () => ({
  connect(next) {
    return next
  },
})
export class TestContext {
  currentTime = 0
  destination = {}
  createAnalyser() {
    return {
      ...connected(),
      getFloatTimeDomainData(a) {
        a.fill(0.125)
      },
    }
  }
  createDynamicsCompressor() {
    return {
      ...connected(),
      threshold: param(),
      ratio: param(),
      knee: param(),
      attack: param(),
      release: param(),
    }
  }
  createBiquadFilter() {
    return { ...connected(), frequency: param(), Q: param(), gain: param() }
  }
  createGain() {
    return { ...connected(), gain: param() }
  }
  createBuffer(channels, length, sr) {
    const audio = Array.from({ length: channels }, () => new Float32Array(length))
    return {
      duration: length / sr,
      sampleRate: sr,
      numberOfChannels: channels,
      getChannelData(i) {
        return audio[i]
      },
      copyToChannel(a, i) {
        audio[i].set(a)
      },
    }
  }
  createBufferSource() {
    return { ...connected(), playbackRate: param(), start() {}, stop() {} }
  }
  decodeAudioData() {
    return this.createBuffer(1, 44100, 44100)
  }
  close() {
    this.state = 'closed'
  }
}

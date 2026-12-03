import * as Tone from 'tone'

const bass = new Tone.MonoSynth({
  oscillator: { type: 'sawtooth' },
  filter: { type: 'lowpass', Q: 6, rolloff: -24 },
  envelope: { attack: 0.005, decay: 0.2, sustain: 0.2, release: 0.1 },
  filterEnvelope: { attack: 0.005, decay: 0.2, sustain: 0.1, release: 0.2, baseFrequency: 200, octaves: 3 },
}).toDestination()

let rootNote = 'F2'
const loop = new Tone.Loop((time) => {
  bass.triggerAttackRelease(rootNote, '16n', time)
}, '16n')
loop.start(0)

export async function start() {
    await Tone.start()
    Tone.getTransport().start()
}

export function stop() {
    Tone.getTransport().stop()
}

export function applySetting(key: string, tempo: number) {
    rootNote = `${key}2`
    Tone.getTransport().bpm.value = tempo
}
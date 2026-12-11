import * as Tone from 'tone'

export type BassStep = {
  notes: string[]
  accent: number
  slide: number
} 

const STEPS = 16

const bass = new Tone.MonoSynth({
  oscillator: { type: 'sawtooth' },
  filter: { type: 'lowpass', Q: 6, rolloff: -24 },
  envelope: { attack: 0.005, decay: 0.2, sustain: 0.2, release: 0.1 },
  filterEnvelope: { attack: 0.005, decay: 0.2, sustain: 0.1, release: 0.2, baseFrequency: 200, octaves: 3 },
}).toDestination()

let pattern: BassStep[] = []
let stepIndex = 0

const loop = new Tone.Loop((time) => {
  const step = pattern[stepIndex]
  stepIndex = (stepIndex + 1) % STEPS
  if (step === undefined || step.notes.length === 0) return
  const length = Tone.Time('16n').toSeconds() / step.notes.length
  step.notes.forEach((note, i) => {
    bass.triggerAttackRelease(note, length, time + i * length)
  })
}, '16n')
loop.start(0)

export async function start() {
    stepIndex = 0
    await Tone.start()
    Tone.getTransport().start()
}

export function stop() {
    Tone.getTransport().stop()
}

export function applyComposition(bass: BassStep[], tempo: number) {
    pattern = bass
    Tone.getTransport().bpm.value = tempo
}
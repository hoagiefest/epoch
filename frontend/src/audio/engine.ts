import * as Tone from 'tone'

export type BassStep = {
  notes: string[]
  accent: number
  slide: number
  ghost: boolean
  tension: number
} 

export type Drums = Record<string, boolean[][]>

const STEPS = 16
const BASE_VELOCITY = 0.6
const ACCENT_BOOST = 0.4
const GHOST_VELOCITY = 0.35
const MIN_GLIDE = 0.05
const GLIDE_RANGE = 0.05
const DUCK_ATTACK = 0.005
const DUCK_RELEASE = 0.15
const WOBBLE_CLOSED = 150
const WOBBLE_OPEN = 2500
const CALM_TENSION = 0.33
const STRONG_TENSION = 0.66
const SWEEP_CLOSED = 300
const SWEEP_OPEN = 18000

const sweepFilter = new Tone.Filter({ type: 'lowpass', frequency: SWEEP_OPEN, rolloff: -12 }).toDestination()
const sidechain = new Tone.Gain(1).connect(sweepFilter)
const sidechain = new Tone.Gain(1). toDestination()

type Patch = {
  synth: Tone.MonoSynth
  legato: boolean
  filter?: Tone.Filter
  sub?: Tone.MonoSynth
}

function makeAcid(): Patch {
  const synth = new Tone.MonoSynth({
    volume: -12,
    oscillator: { type: 'sawtooth' },
    filter: { type: 'lowpass', Q: 6, rolloff: -24 },
    envelope: { attack: 0.005, decay: 0.2, sustain: 0.2, release: 0.1 },
    filterEnvelope: { attack: 0.005, decay: 0.2, sustain: 0.1, release: 0.2, baseFrequency: 200, octaves: 3 },    
  }).connect(sidechain)
  return { synth, legato: false }
}

function makeWobble(): Patch {
  const wobbleFilter = new Tone.Filter({ type: 'lowpass', frequency: WOBBLE_CLOSED, Q: 8, rolloff: -24 }).connect(sidechain)
  const synth = new Tone.MonoSynth({
    volume: -14,
    oscillator: { type: 'fatsawtooth', count: 3, spread: 30 }, 
    filter: { type: 'lowpass', Q: 1, rolloff: -12 },
    envelope: { attack: 0.01, decay: 0.1, sustain: 0.9, release: 0.1 },
    filterEnvelope: { attack: 0.01, decay: 0.1, sustain: 1, release: 0.1, baseFrequency: 8000, octaves: 0 },
  }).connect(wobbleFilter)
  const sub = new Tone.MonoSynth({
    volume: -12,
    oscillator: { type: 'sine' },
    envelope: { attack: 0.01, decay: 0.1, sustain: 1, release: 0.1 },
    filterEnvelope: { attack: 0.01, decay: 0.1, sustain: 1, release: 0.1, baseFrequency: 8000, octaves: 0 },
  }).connect(sidechain)
  return { synth, legato: true, filter: wobbleFilter, sub}
}

const patches: Record<string, Patch> = {
  acid: makeAcid(),
  wobble: makeWobble(),
}

let patch = patches.acid
let bass = patch.synth
let duckLevel = 0.3
let drums: Drums = {}
let sweep = false
let tempo = 140

const kick = new Tone.MembraneSynth({
  volume: -8,
  pitchDecay: 0.05,
  octaves: 6,
  envelope: { attack: 0.001, decay: 0.4, sustain: 0, release: 0.1 },
}).toDestination()

const snareTone = new Tone.Filter({ type: 'bandpass', frequency: 1800, Q: 0.8 }).toDestination()

const snare = new Tone.NoiseSynth({
  volume: -12,
  noise: { type: 'white' },
  envelope: { attack: 0.001, decay: 0.18, sustain: 0 },
}).connect(snareTone)

const snareBody = new Tone.MembraneSynth({
  volume: -18,
  pitchDecay: 0.02,
  octaves: 2,
  envelope: { attack: 0.001, decay: 0.12, sustain: 0, release: 0.05 },
}).toDestination()

const hat = new Tone.MetalSynth({
  volume: -26,
  envelope: { attack: 0.001, decay: 0.05, release: 0.01 },
  harmonicity: 5.1,
  modulationIndex: 32,
  resonance: 6000,
  octaves: 1.5,
}).toDestination()

let pattern: BassStep[] = []
let position = 0
let pending: { bars: BassStep[][]; tempo: number; sound: string; duck: number; drums: Drums } | null = null
let wobbleCycle = 4
let wobblePosition = 0

function slidesInto(from: BassStep | undefined, to: BassStep | undefined) {
  return from !== undefined && from.notes.length > 0 && !from.ghost && to !== undefined && to.notes.length > 0 && to.slide > 0
}

function duck(time: number) {
  sidechain.gain.setValueAtTime(1, time)
  sidechain.gain.linearRampToValueAtTime(duckLevel, time + DUCK_ATTACK)
  sidechain.gain.linearRampToValueAtTime(1, time + DUCK_ATTACK + DUCK_RELEASE)
}

function startPhrase(time: number) {
  sweepFilter.frequency.cancelScheduledValues(time)
  if (!sweep) {
    sweepFilter.frequency.setValueAtTime(SWEEP_OPEN, time)
    return
  }
  const bars = pattern.length / STEPS
  const phraseSeconds = bars * 4 * 60 / tempo
  sweepFilter.frequency.setValueAtTime(SWEEP_CLOSED, time)
  sweepFilter.frequency.exponentialRampToValueAtTime(SWEEP_OPEN, time + phraseSeconds)
}

function playSnare(time: number) {
  snare.triggerAttackRelease('16n', time)
  snareBody.triggerAttackRelease('G2', '16n', time)
}

function playLegato(step: BassStep | undefined, time: number) {
  if (step !== undefined && step.notes.length > 0) {
    if (step.ghost) {
      bass.setNote(step.notes[0], time)
      patch.sub?.setNote(step.notes[0], time)
    } else {
      wobbleCycle = stepsPerWobble(step.tension)
      wobblePosition = 0
      const velocity = BASE_VELOCITY + ACCENT_BOOST * step.accent
      bass.triggerAttack(step.notes[0], time, velocity)
      patch.sub?.triggerAttack(step.notes[0], time, velocity)
    }
  }
  if (patch.filter !== undefined) wobble(patch.filter, time)
  wobblePosition += 1
}

function stepsPerWobble(tension: number) {
  if (tension >= STRONG_TENSION) return 1
  if (tension >= CALM_TENSION) return 2
  return 4
}

function wobbleFrequency(cycles: number) {
  const phase = cycles %1
  const openness = 1 - Math.abs(2 * phase - 1)
  return WOBBLE_CLOSED + (WOBBLE_OPEN - WOBBLE_CLOSED) * openness
}

function wobble(filter: Tone.Filter, time: number) {
  const sixteenth = Tone.Time('16n').toSeconds()
  const [start, middle, end] = [0, 0.5, 1].map((offset) => wobbleFrequency((wobblePosition + offset) / wobbleCycle))
  filter.frequency.setValueAtTime(start, time)
  filter.frequency.linearRampToValueAtTime(middle, time + sixteenth / 2)
  filter.frequency.linearRampToValueAtTime(end, time + sixteenth)
}

const loop = new Tone.Loop((time) => {
  if (position % STEPS === 0 && pending !== null) {
    pattern = pending.bars.flat()
    Tone.getTransport().bpm.setValueAtTime(pending.tempo, time)
    bass.triggerRelease(time)
    patch.sub?.triggerRelease(time)
    patch = patches[pending.sound] ?? patches.acid
    bass = patch.synth
    duckLevel = pending.duck
    drums = pending.drums
    tempo = pending.tempo
    sweep = pending.sweep
    pending = null
    position = 0
  }
  if (position === 0) {
    startPhrase(time)
  }
  const bar = Math.floor(position / STEPS)
  const barStep = position % STEPS
  if (drums.kick?.[bar]?.[barStep]) {
    kick.triggerAttackRelease('C1', '16n', time)
    duck(time)
  }
  if (drums.snare?.[bar]?.[barStep]) {
    playSnare(time)
  }
  if (drums.hat?.[bar]?.[barStep]) {
    hat.triggerAttackRelease(200, '32n', time, 0.6)
  }
  const length = pattern.length || STEPS
  const previous = pattern[(position + length - 1) % length]
  const step = pattern[position]
  position = (position + 1) % length
  const next = pattern[position]
  if (patch.legato) {
    playLegato(step, time)
    return
  }
  if (step === undefined || step.notes.length === 0) return
  const note = step.notes[0]
  if (slidesInto(previous, step)) {
    bass.portamento = MIN_GLIDE + GLIDE_RANGE * step.slide
    bass.setNote(note, time)
  } else {
    bass.portamento = 0
    const velocity = step.ghost ? GHOST_VELOCITY : BASE_VELOCITY + ACCENT_BOOST * step.accent
    bass.triggerAttack(note, time, velocity)
  }
  if (!slidesInto(step, next)) {
    bass.triggerRelease(time + Tone.Time('16n').toSeconds())
  }
}, '16n')
loop.start(0)

export async function start() {
    position = 0
    await Tone.start()
    Tone.getTransport().start()
}

export function stop() {
    Tone.getTransport().stop()
    bass.triggerRelease()
    patch.sub?.triggerRelease()
}

export function applyComposition(newPhrase: BassStep[][], tempo: number, sound: string, duck: number, newDrums: Drums, newSweep: boolean) {
    pending = { bars: newPhrase, tempo, sound, duck, drums: newDrums, sweep: newSweep }
}
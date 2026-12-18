import { useEffect, useState } from 'react'
import './App.css'
import { applyComposition, start, stop, type BassStep, type Drums } from './audio/engine'

type MusicalSetting = {
  key: string
  scale: string
  tempo: number
}

type Composition = {
  setting: MusicalSetting
  bass: BassStep[][]
  bass_sound: string
  duck_level: number
  drums: Drums
  section: string
  sweep: boolean
}

function shiftDate(date: string, days: number): string {
  if (date === '') return date
  const day = new Date(`${date}T00:00:00Z`)
  day.setUTCDate(day.getUTCDate() + days)
  return day.toISOString().slice(0, 10)
}

const API_URL = import.meta.env.VITE_API_URL ?? ''

function App() {
  const [composition, setComposition] = useState<Composition | null>(null)
  const [date, setDate] = useState<string>('2026-09-02')
  const [playing, setPlaying] = useState(false)
  const [styles, setStyles] = useState<Record<string, string>>({})
  const [style, setStyle] = useState('hard_techno')
  useEffect(() => {
    fetch(`${API_URL}/api/styles`)
    .then((response) => response.json())
    .then((data: Record<string, string>) => setStyles(data))
  }, [])
  useEffect(() => {
    if (date === '') return
    fetch(`${API_URL}/api/composition?date=${date}&style=${style}`)
      .then((response) => response.json())
      .then((data: Composition) => setComposition(data))
  }, [date, style])
  useEffect(() => {
    if (composition === null) return
    applyComposition(composition.bass, composition.setting.tempo, composition.bass_sound, composition.duck_level, composition.drums, composition.sweep)
  }, [composition])
  useEffect(() => {
    function handleKey(event: KeyboardEvent) {
      if (event.target instanceof HTMLInputElement) return
      if (event.key === 'ArrowLeft') setDate((current) => shiftDate(current, -1))
      if (event.key === 'ArrowRight') setDate((current) => shiftDate(current, 1))
    }
    window.addEventListener('keydown', handleKey)
    return () => window.removeEventListener('keydown', handleKey)
  }, [])

  async function togglePlay() {
    if (playing) {
      stop()
      setPlaying(false)
    } else {
      await start()
      setPlaying(true)
    }
  }

  return (
    <main>
      <h1>Epoch</h1>
      <button onClick={() => setDate(shiftDate(date, -1))} disabled={date === ''}>
        ← Prev day
      </button>
      <input
        type="date"
        value={date}
        onChange={(e) => setDate(e.target.value)}
      />
      <button onClick={() => setDate(shiftDate(date, 1))} disabled={date === ''}>
        Next day →
      </button>
      <button onClick={togglePlay}>
        {playing ? 'Stop' : 'Play'}
      </button>
      <div>
        {Object.entries(styles).map(([key, name]) => (
          <button key={key} onClick={() => setStyle(key)} aria-pressed={key === style} >
            {name}
          </button>
        ))}
      </div>
      {composition === null ? (
        <p>Reading the sky… (the first visit can take up to a minute while the server wakes up)</p>
      ) : (
        <p>
          {composition.setting.key} {composition.setting.scale} · {composition.setting.tempo} BPM
        </p>
      )}
    </main>
  )
}

export default App
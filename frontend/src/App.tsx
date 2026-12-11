import { useEffect, useState } from 'react'
import './App.css'
import { applyComposition, start, stop, type BassStep } from './audio/engine'

type MusicalSetting = {
  key: string
  scale: string
  tempo: number
}

type Composition = {
  setting: MusicalSetting
  bass: BassStep[]
}

function App() {
  const [composition, setComposition] = useState<Composition | null>(null)
  const [date, setDate] = useState<string>('2026-09-02')
  const [playing, setPlaying] = useState(false)
  useEffect(() => {
    if (date === '') return
    fetch(`/api/composition?date=${date}`)
      .then((response) => response.json())
      .then((data: Composition) => setComposition(data))
  }, [date])
  useEffect(() => {
    if (composition === null) return
    applyComposition(composition.bass, composition.setting.tempo)
  }, [composition])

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
      <input
        type="date"
        value={date}
        onChange={(e) => setDate(e.target.value)}
      />
      <button onClick={togglePlay}>
        {playing ? 'Stop' : 'Play'}
      </button>
      {composition === null ? (
        <p>Reading the sky...</p>
      ) : (
        <p>
          {composition.setting.key} {composition.setting.scale} · {composition.setting.tempo} BPM
        </p>
      )}
    </main>
  )
}

export default App
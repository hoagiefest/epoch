import { useEffect, useState } from 'react'
import './App.css'
import { applySetting, start, stop } from './audio/engine'

type MusicalSetting = {
  key: string
  scale: string
  tempo: number
}

function App() {
  const [setting, setSetting] = useState<MusicalSetting | null>(null)
  const [date, setDate] = useState<string>('2026-09-02')
  const [playing, setPlaying] = useState(false)
  useEffect(() => {
    if (date === '') return
    fetch(`/api/setting?date=${date}`)
      .then((response) => response.json())
      .then((data: MusicalSetting) => setSetting(data))
  }, [date])
  useEffect(() => {
    if (setting === null) return
    applySetting(setting.key, setting.tempo)
  }, [setting])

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
      {setting === null ? (
        <p>Reading the sky...</p>
      ) : (
        <p>
          {setting.key} {setting.scale} · {setting.tempo} BPM
        </p>
      )}
    </main>
  )
}

export default App
import { useEffect, useState } from 'react'
import './App.css'

type MusicalSetting = {
  key: string
  scale: string
  tempo: number
}

function App() {
  const [setting, setSetting] = useState<MusicalSetting | null>(null)
  const [date, setDate] = useState<string>('2026-09-02')
  useEffect(() => {
    fetch(`/api/setting?date=${date}`)
      .then((response) => response.json())
      .then((data) => setSetting(data))
  }, [date])

  return (
    <main>
      <h1>Epoch</h1>
      <input
        type="date"
        value={date}
        onChange={(e) => setDate(e.target.value)}
      />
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
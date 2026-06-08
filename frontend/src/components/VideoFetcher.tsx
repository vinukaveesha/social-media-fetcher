import { useState } from 'react'
import axios from 'axios'
import api from '../services/api'

type FetchResponse = {
  video_url: string
}

export default function VideoFetcher() {
  const [url, setUrl] = useState('')
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)
  const [videoUrl, setVideoUrl] = useState<string | null>(null)

  const handleFetch = async (event: React.FormEvent) => {
    event.preventDefault()
    setError(null)
    setVideoUrl(null)

    if (!url.trim()) {
      setError('Please enter a valid URL.')
      return
    }

    setLoading(true)
    try {
      const response = await api.post<FetchResponse>('/fetch-video', { url })
      setVideoUrl(response.data.video_url)
    } catch (err) {
      if (axios.isAxiosError(err)) {
        const detail = err.response?.data?.detail
        if (typeof detail === 'string') {
          setError(detail)
        } else {
          setError('Failed to fetch video URL. Check the input and try again.')
        }
      } else {
        setError('Unexpected error occurred. Please try again.')
      }
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="card">
      <h1>Social Video Fetcher</h1>
      <p className="subtitle">Paste a social media video link to preview it.</p>

      <form className="form" onSubmit={handleFetch}>
        <input
          type="url"
          placeholder="https://..."
          value={url}
          onChange={(e) => setUrl(e.target.value)}
          className="input"
          required
        />
        <button className="button" type="submit" disabled={loading}>
          {loading ? 'Fetching...' : 'Fetch Video'}
        </button>
      </form>

      {error && <div className="error">{error}</div>}

      {videoUrl && (
        <div className="player">
          <video controls src={videoUrl} />
        </div>
      )}
    </div>
  )
}

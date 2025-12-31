import { useState } from 'react'
import ImageUpload from '@/components/ImageUpload'
import CameraCapture from '@/components/CameraCapture'
import ResultsDisplay from '@/components/ResultsDisplay'
import AestheticExplorer from '@/components/AestheticExplorer'
import { AestheticResult } from '@/types'

export default function Home() {
  const [results, setResults] = useState<AestheticResult[] | null>(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)
  const [showExplorer, setShowExplorer] = useState(false)
  const [inputMode, setInputMode] = useState<'upload' | 'camera'>('upload')

  const handleAnalysis = async (file: File) => {
    setLoading(true)
    setError(null)
    setResults(null)

    try {
      // Validate file size (max 10MB)
      if (file.size > 10 * 1024 * 1024) {
        throw new Error('Image file is too large. Maximum size is 10MB.')
      }

      // Validate file type
      if (!file.type.startsWith('image/')) {
        throw new Error('Please select a valid image file (JPG, PNG, etc.)')
      }

      const formData = new FormData()
      formData.append('file', file)

      const response = await fetch('http://localhost:8000/analyze', {
        method: 'POST',
        body: formData,
      })

      if (!response.ok) {
        let errorMessage = 'Analysis failed'
        try {
          const errorData = await response.json()
          errorMessage = errorData.detail || errorMessage
        } catch (e) {
          errorMessage = `Server error: ${response.status} ${response.statusText}`
        }
        throw new Error(errorMessage)
      }

      const data = await response.json()
      
      if (!data.aesthetics || data.aesthetics.length === 0) {
        throw new Error('No aesthetics detected in the image. Please try a different image.')
      }

      setResults(data.aesthetics)
    } catch (err) {
      const errorMessage = err instanceof Error ? err.message : 'An error occurred while processing the image'
      setError(errorMessage)
      console.error('Analysis error:', err)
    } finally {
      setLoading(false)
    }
  }

  return (
    <main className="min-h-screen bg-gradient-to-br from-slate-50 to-slate-100 dark:from-slate-900 dark:to-slate-800">
      <div className="container mx-auto px-4 py-8">
        {/* Header */}
        <header className="text-center mb-12">
          <h1 className="text-5xl font-bold mb-4 bg-gradient-to-r from-purple-600 to-pink-600 bg-clip-text text-transparent">
            Aesthetica Decoder
          </h1>
          <p className="text-xl text-slate-600 dark:text-slate-300 max-w-2xl mx-auto">
            Translate visual fashion cues into interpretable aesthetic identities.
            <br />
            <span className="text-sm italic">"Teach machines to see culture, not just clothes."</span>
          </p>
        </header>

        {/* Navigation */}
        <nav className="flex justify-center gap-4 mb-8">
          <button
            onClick={() => setShowExplorer(false)}
            className={`px-6 py-2 rounded-lg font-medium transition-colors ${
              !showExplorer
                ? 'bg-purple-600 text-white'
                : 'bg-white dark:bg-slate-700 text-slate-700 dark:text-slate-300 hover:bg-slate-100 dark:hover:bg-slate-600'
            }`}
          >
            Analyze Outfit
          </button>
          <button
            onClick={() => setShowExplorer(true)}
            className={`px-6 py-2 rounded-lg font-medium transition-colors ${
              showExplorer
                ? 'bg-purple-600 text-white'
                : 'bg-white dark:bg-slate-700 text-slate-700 dark:text-slate-300 hover:bg-slate-100 dark:hover:bg-slate-600'
            }`}
          >
            Explore Aesthetics
          </button>
        </nav>

        {/* Main Content */}
        {showExplorer ? (
          <AestheticExplorer />
        ) : (
          <div className="max-w-4xl mx-auto">
            {/* Input Mode Toggle */}
            <div className="flex justify-center gap-4 mb-6">
              <button
                onClick={() => setInputMode('upload')}
                className={`px-6 py-2 rounded-lg font-medium transition-colors ${
                  inputMode === 'upload'
                    ? 'bg-purple-600 text-white'
                    : 'bg-white dark:bg-slate-700 text-slate-700 dark:text-slate-300 hover:bg-slate-100 dark:hover:bg-slate-600'
                }`}
              >
                📁 Upload Image
              </button>
              <button
                onClick={() => setInputMode('camera')}
                className={`px-6 py-2 rounded-lg font-medium transition-colors ${
                  inputMode === 'camera'
                    ? 'bg-purple-600 text-white'
                    : 'bg-white dark:bg-slate-700 text-slate-700 dark:text-slate-300 hover:bg-slate-100 dark:hover:bg-slate-600'
                }`}
              >
                📷 Camera
              </button>
            </div>

            {inputMode === 'upload' ? (
              <ImageUpload onUpload={handleAnalysis} loading={loading} />
            ) : (
              <CameraCapture onCapture={handleAnalysis} loading={loading} />
            )}
            
            {error && (
              <div className="mt-6 p-4 bg-red-100 dark:bg-red-900/30 border border-red-400 dark:border-red-700 text-red-700 dark:text-red-300 rounded-lg">
                {error}
              </div>
            )}

            {results && <ResultsDisplay results={results} />}
          </div>
        )}
      </div>
    </main>
  )
}


import { useState, useEffect } from 'react'
import { motion } from 'framer-motion'
import { AestheticInfo } from '@/types'

export default function AestheticExplorer() {
  const [aesthetics, setAesthetics] = useState<AestheticInfo[]>([])
  const [loading, setLoading] = useState(true)
  const [selectedAesthetic, setSelectedAesthetic] = useState<string | null>(null)
  const [details, setDetails] = useState<any>(null)

  useEffect(() => {
    fetchAesthetics()
  }, [])

  const fetchAesthetics = async () => {
    try {
      const response = await fetch('http://localhost:8000/aesthetics')
      if (response.ok) {
        const data = await response.json()
        setAesthetics(data)
      }
    } catch (error) {
      console.error('Failed to fetch aesthetics:', error)
    } finally {
      setLoading(false)
    }
  }

  const fetchDetails = async (name: string) => {
    try {
      const response = await fetch(`http://localhost:8000/aesthetics/${encodeURIComponent(name)}`)
      if (response.ok) {
        const data = await response.json()
        setDetails(data)
        setSelectedAesthetic(name)
      }
    } catch (error) {
      console.error('Failed to fetch details:', error)
    }
  }

  if (loading) {
    return (
      <div className="text-center py-12">
        <div className="text-slate-600 dark:text-slate-400">Loading aesthetics...</div>
      </div>
    )
  }

  return (
    <div className="max-w-6xl mx-auto">
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Aesthetics List */}
        <div className="lg:col-span-1">
          <h2 className="text-2xl font-bold text-slate-800 dark:text-slate-200 mb-4">
            Aesthetic Taxonomy
          </h2>
          <div className="space-y-2 max-h-[600px] overflow-y-auto">
            {aesthetics.map((aesthetic, index) => (
              <motion.button
                key={aesthetic.name}
                initial={{ opacity: 0, x: -20 }}
                animate={{ opacity: 1, x: 0 }}
                transition={{ delay: index * 0.05 }}
                onClick={() => fetchDetails(aesthetic.name)}
                className={`
                  w-full text-left p-4 rounded-lg transition-all
                  ${
                    selectedAesthetic === aesthetic.name
                      ? 'bg-purple-600 text-white shadow-lg'
                      : 'bg-white dark:bg-slate-800 text-slate-700 dark:text-slate-300 hover:bg-slate-100 dark:hover:bg-slate-700'
                  }
                `}
              >
                <div className="font-semibold">{aesthetic.name}</div>
                <div
                  className={`text-sm mt-1 ${
                    selectedAesthetic === aesthetic.name
                      ? 'text-purple-100'
                      : 'text-slate-500 dark:text-slate-400'
                  }`}
                >
                  {aesthetic.explanation}
                </div>
              </motion.button>
            ))}
          </div>
        </div>

        {/* Details Panel */}
        <div className="lg:col-span-2">
          {details ? (
            <motion.div
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              className="bg-white dark:bg-slate-800 rounded-lg shadow-lg p-6"
            >
              <h2 className="text-3xl font-bold text-slate-800 dark:text-slate-200 mb-4">
                {selectedAesthetic}
              </h2>

              <div className="space-y-6">
                {/* Explanation */}
                <div>
                  <h3 className="text-lg font-semibold text-slate-700 dark:text-slate-300 mb-2">
                    Explanation
                  </h3>
                  <p className="text-slate-600 dark:text-slate-400 leading-relaxed">
                    {details.explanation}
                  </p>
                </div>

                {/* Historical Context */}
                <div>
                  <h3 className="text-lg font-semibold text-slate-700 dark:text-slate-300 mb-2">
                    Historical Context
                  </h3>
                  <p className="text-slate-600 dark:text-slate-400 leading-relaxed">
                    {details.historical_context}
                  </p>
                </div>

                {/* Cultural Signals */}
                <div>
                  <h3 className="text-lg font-semibold text-slate-700 dark:text-slate-300 mb-2">
                    Cultural Signals
                  </h3>
                  <ul className="space-y-2">
                    {details.cultural_signals.map((signal: string, idx: number) => (
                      <li
                        key={idx}
                        className="text-slate-600 dark:text-slate-400 flex items-start gap-2"
                      >
                        <span className="text-purple-500 mt-1">•</span>
                        <span>{signal}</span>
                      </li>
                    ))}
                  </ul>
                </div>
              </div>
            </motion.div>
          ) : (
            <div className="bg-white dark:bg-slate-800 rounded-lg shadow-lg p-12 text-center">
              <p className="text-slate-500 dark:text-slate-400">
                Select an aesthetic from the list to view detailed information
              </p>
            </div>
          )}
        </div>
      </div>
    </div>
  )
}


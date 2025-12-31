import { useState } from 'react'
import { AestheticResult } from '@/types'

interface ResultsDisplayProps {
  results: AestheticResult[]
}

export default function ResultsDisplay({ results }: ResultsDisplayProps) {
  const [expandedIndex, setExpandedIndex] = useState<number | null>(null)

  // Sort by confidence
  const sortedResults = [...results].sort((a, b) => b.confidence - a.confidence)

  return (
    <div
      className="mt-8 space-y-6 transition-opacity duration-300"
    >
      <h2 className="text-3xl font-bold text-slate-800 dark:text-slate-200 mb-6">
        Aesthetic Breakdown
      </h2>

      {/* Summary Bar */}
      <div className="bg-white dark:bg-slate-800 rounded-lg p-6 shadow-lg">
        <div className="flex flex-wrap gap-2 items-center">
          <span className="text-sm font-medium text-slate-600 dark:text-slate-400">
            Detected:
          </span>
          {sortedResults.map((result, index) => (
            <span
              key={result.name}
              className="px-3 py-1 rounded-full text-sm font-medium"
              style={{
                backgroundColor: `hsl(${index * 60}, 70%, 90%)`,
                color: `hsl(${index * 60}, 70%, 30%)`,
              }}
            >
              {result.confidence.toFixed(1)}% {result.name}
            </span>
          ))}
        </div>
      </div>

      {/* Action Buttons */}
      <div className="flex gap-4 justify-center mt-6">
        <button
          onClick={() => {
            const text = sortedResults
              .map(r => `${r.confidence.toFixed(1)}% ${r.name}`)
              .join(' · ')
            navigator.clipboard.writeText(text)
            alert('Results copied to clipboard!')
          }}
          className="px-6 py-2 bg-purple-600 hover:bg-purple-700 text-white rounded-lg font-medium transition-colors"
        >
          📋 Copy Results
        </button>
        <button
          onClick={() => {
            const text = sortedResults
              .map(r => `${r.name} (${r.confidence.toFixed(1)}%)\n${r.explanation}\n\nHistorical Context: ${r.historical_context}\n\nCultural Signals:\n${r.cultural_signals.map(s => `• ${s}`).join('\n')}`)
              .join('\n\n---\n\n')
            const blob = new Blob([text], { type: 'text/plain' })
            const url = URL.createObjectURL(blob)
            const a = document.createElement('a')
            a.href = url
            a.download = 'aesthetic-analysis.txt'
            a.click()
            URL.revokeObjectURL(url)
          }}
          className="px-6 py-2 bg-slate-600 hover:bg-slate-700 text-white rounded-lg font-medium transition-colors"
        >
          💾 Save Analysis
        </button>
      </div>

      {/* Detailed Results */}
      <div className="space-y-4 mt-6">
        {sortedResults.map((result, index) => (
          <div
            key={result.name}
            className="bg-white dark:bg-slate-800 rounded-lg shadow-lg overflow-hidden transition-opacity duration-300"
            style={{ animationDelay: `${index * 0.1}s` }}
          >
            <button
              onClick={() => setExpandedIndex(expandedIndex === index ? null : index)}
              className="w-full p-6 text-left flex items-center justify-between hover:bg-slate-50 dark:hover:bg-slate-700 transition-colors"
            >
              <div className="flex items-center gap-4 flex-1">
                <div className="flex-1">
                  <h3 className="text-xl font-bold text-slate-800 dark:text-slate-200">
                    {result.name}
                  </h3>
                  <p className="text-sm text-slate-600 dark:text-slate-400 mt-1">
                    {result.explanation}
                  </p>
                </div>
                <div className="flex items-center gap-4">
                  <div className="text-right">
                    <div className="text-2xl font-bold text-purple-600 dark:text-purple-400">
                      {result.confidence.toFixed(1)}%
                    </div>
                    <div className="text-xs text-slate-500 dark:text-slate-400">
                      confidence
                    </div>
                  </div>
                  <svg
                    className={`w-5 h-5 text-slate-400 transition-transform ${
                      expandedIndex === index ? 'rotate-180' : ''
                    }`}
                    fill="none"
                    stroke="currentColor"
                    viewBox="0 0 24 24"
                  >
                    <path
                      strokeLinecap="round"
                      strokeLinejoin="round"
                      strokeWidth={2}
                      d="M19 9l-7 7-7-7"
                    />
                  </svg>
                </div>
              </div>
            </button>

            {expandedIndex === index && (
                <div
                  className="overflow-hidden transition-all duration-300"
                >
                  <div className="px-6 pb-6 space-y-4 border-t border-slate-200 dark:border-slate-700 pt-4">
                    {/* Historical Context */}
                    <div>
                      <h4 className="font-semibold text-slate-700 dark:text-slate-300 mb-2">
                        Historical Context
                      </h4>
                      <p className="text-sm text-slate-600 dark:text-slate-400 leading-relaxed">
                        {result.historical_context}
                      </p>
                    </div>

                    {/* Cultural Signals */}
                    <div>
                      <h4 className="font-semibold text-slate-700 dark:text-slate-300 mb-2">
                        Cultural Signals
                      </h4>
                      <ul className="space-y-2">
                        {result.cultural_signals.map((signal, idx) => (
                          <li
                            key={idx}
                            className="text-sm text-slate-600 dark:text-slate-400 flex items-start gap-2"
                          >
                            <span className="text-purple-500 mt-1">•</span>
                            <span>{signal}</span>
                          </li>
                        ))}
                      </ul>
                    </div>
                  </div>
                </div>
              )}
          </div>
        ))}
      </div>
    </div>
  )
}


import { useState } from 'react'
import './InputSection.css'

export default function InputSection({ onAnalyze, loading }) {
  const [query, setQuery] = useState('')
  const [modelProvider, setModelProvider] = useState('openai')

  const handleSubmit = (e) => {
    e.preventDefault()
    if (query.trim()) {
      onAnalyze(query, modelProvider)
    }
  }

  const handleKeyPress = (e) => {
    if (e.key === 'Enter' && e.ctrlKey && query.trim()) {
      handleSubmit(e)
    }
  }

  const placeholders = [
    'Analyze Apple stock performance and market trends...',
    'What are the current economic indicators affecting tech stocks?',
    'Provide sector analysis for renewable energy investments...',
    'Analyze investment opportunities in the banking sector...',
  ]

  const randomPlaceholder = placeholders[Math.floor(Math.random() * placeholders.length)]

  return (
    <section className="input-section">
      <div className="input-container">
        <form onSubmit={handleSubmit} className="analysis-form">
          <div className="query-input-wrapper">
            <textarea
              className="query-input"
              value={query}
              onChange={(e) => setQuery(e.target.value)}
              onKeyPress={handleKeyPress}
              placeholder={randomPlaceholder}
              disabled={loading}
              rows="4"
            />
            <div className="input-hint">
              {loading ? (
                <span className="loading-hint">Processing your analysis...</span>
              ) : (
                <span className="hint-text">
                  {query.length > 0 && `${query.length} characters`}
                  {query.length === 0 && 'Tip: Press Ctrl+Enter to submit'}
                </span>
              )}
            </div>
          </div>

          <div className="input-controls">
            <div className="model-selector">
              <label htmlFor="model">Model</label>
              <select
                id="model"
                value={modelProvider}
                onChange={(e) => setModelProvider(e.target.value)}
                disabled={loading}
                className="model-select"
              >
                <option value="openai">OpenAI (GPT-4o Mini)</option>
                <option value="local model">Local Model</option>
              </select>
            </div>

            <button
              type="submit"
              className="analyze-button"
              disabled={!query.trim() || loading}
            >
              <span>{loading ? 'Analyzing...' : 'Analyze'}</span>
            </button>
          </div>
        </form>

        <div className="quick-examples">
          <p className="examples-title">Quick Examples</p>
          <div className="examples-grid">
            <button
              className="example-tag"
              onClick={() => setQuery('Analyze current market sentiment for technology stocks')}
              disabled={loading}
            >
              Market Sentiment
            </button>
            <button
              className="example-tag"
              onClick={() => setQuery('What are the latest economic indicators affecting investments?')}
              disabled={loading}
            >
              Economic Indicators
            </button>
            <button
              className="example-tag"
              onClick={() => setQuery('Provide investment trends analysis for 2025')}
              disabled={loading}
            >
              Investment Trends
            </button>
            <button
              className="example-tag"
              onClick={() => setQuery('Sector analysis: Finance and Banking')}
              disabled={loading}
            >
              Sector Analysis
            </button>
          </div>
        </div>
      </div>
    </section>
  )
}

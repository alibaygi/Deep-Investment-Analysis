import { useState } from 'react'
import './AnalysisResults.css'

export default function AnalysisResults({ data }) {
  const [expandedSections, setExpandedSections] = useState({
    report: true,
    files: false,
  })

  const toggleSection = (section) => {
    setExpandedSections((prev) => ({
      ...prev,
      [section]: !prev[section],
    }))
  }

  const parseReportContent = (report) => {
    // Split by markdown headings
    const sections = report.split(/(?=^## )/m)
    return sections
  }

  const renderMarkdown = (text) => {
    // Simple markdown rendering
    return text
      .split('\n')
      .map((line, idx) => {
        if (line.startsWith('## ')) {
          return <h2 key={idx} className="report-subheading">{line.replace('## ', '')}</h2>
        }
        if (line.startsWith('### ')) {
          return <h3 key={idx} className="report-subheading-3">{line.replace('### ', '')}</h3>
        }
        if (line.startsWith('- ')) {
          return <li key={idx}>{line.replace('- ', '')}</li>
        }
        if (line.startsWith('```')) {
          return null
        }
        if (line.trim()) {
          return <p key={idx}>{line}</p>
        }
        return null
      })
  }

  const hasFiles = data.report && data.report.includes('## Generated Analysis Files')

  return (
    <section className="results-section">
      <div className="results-header">
        <div className="results-title">
          <h2>Analysis Results</h2>
        </div>
        <span className={`status-badge ${data.status}`}>
          {data.status === 'success' ? 'Completed' : 'Processing'}
        </span>
      </div>

      <div className="results-container">
        {/* Main Report */}
        <div className="result-card">
          <button
            className="card-header"
            onClick={() => toggleSection('report')}
          >
            <span className="header-title">Investment Analysis Report</span>
            <span className={`expand-icon ${expandedSections.report ? 'expanded' : ''}`}>
              ▼
            </span>
          </button>

          {expandedSections.report && (
            <div className="card-content">
              <div className="report-content">
                {data.report && data.report.length > 0 ? (
                  <>
                    {renderMarkdown(
                      data.report
                        .split('## Generated Analysis Files')[0]
                        .trim()
                    )}
                  </>
                ) : (
                  <p className="empty-message">No report available</p>
                )}
              </div>
            </div>
          )}
        </div>

        {/* Generated Files */}
        {hasFiles && (
          <div className="result-card">
            <button
              className="card-header"
              onClick={() => toggleSection('files')}
            >
              <span className="header-title">Generated Files</span>
              <span className={`expand-icon ${expandedSections.files ? 'expanded' : ''}`}>
                ▼
              </span>
            </button>

            {expandedSections.files && (
              <div className="card-content">
                <div className="files-content">
                  {data.report && data.report.includes('## Generated Analysis Files') ? (
                    <div className="files-list">
                      {data.report
                        .split('## Generated Analysis Files')[1]
                        .trim()
                        .split('### ')
                        .filter((file) => file.trim())
                        .map((file, idx) => {
                          const [filename, ...content] = file.split('\n')
                          return (
                            <div key={idx} className="file-item">
                              <div className="file-name">{filename}</div>
                              <pre className="file-preview">
                                {content.join('\n').trim()}
                              </pre>
                            </div>
                          )
                        })}
                    </div>
                  ) : (
                    <p className="empty-message">No files generated</p>
                  )}
                </div>
              </div>
            )}
          </div>
        )}

        {/* Metadata */}
        <div className="result-card metadata-card">
          <div className="metadata-grid">
            <div className="metadata-item">
              <span className="metadata-label">Status</span>
              <span className="metadata-value">
                {data.status === 'success' ? '✓ Success' : '⏳ Processing'}
              </span>
            </div>
            <div className="metadata-item">
              <span className="metadata-label">Report Length</span>
              <span className="metadata-value">
                {data.report ? `${data.report.length} characters` : '0 characters'}
              </span>
            </div>
            <div className="metadata-item">
              <span className="metadata-label">Generated At</span>
              <span className="metadata-value">
                {new Date().toLocaleTimeString()}
              </span>
            </div>
          </div>
        </div>
      </div>

      {/* Copy and Export Actions */}
      <div className="results-actions">
        <button
          className="action-button"
          onClick={() => {
            navigator.clipboard.writeText(data.report || '')
            alert('Report copied to clipboard!')
          }}
        >
          Copy Report
        </button>
        <button
          className="action-button"
          onClick={() => {
            const element = document.createElement('a')
            const file = new Blob([data.report || ''], { type: 'text/plain' })
            element.href = URL.createObjectURL(file)
            element.download = `analysis-${Date.now()}.txt`
            document.body.appendChild(element)
            element.click()
            document.body.removeChild(element)
          }}
        >
          Download Report
        </button>
      </div>
    </section>
  )
}

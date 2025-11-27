import './LoadingSpinner.css'

export default function LoadingSpinner() {
  const tips = [
    'Searching market data...',
    'Analyzing trends...',
    'Processing insights...',
    'Running analysis...',
  ]

  const randomTip = tips[Math.floor(Math.random() * tips.length)]

  return (
    <div className="loading-container">
      <div className="spinner">
        <div className="spinner-circle"></div>
        <div className="spinner-circle"></div>
        <div className="spinner-circle"></div>
      </div>
      <div className="loading-text">
        <p className="loading-title">Deep Investment Analysis</p>
        <p className="loading-tip">{randomTip}</p>
      </div>
    </div>
  )
}

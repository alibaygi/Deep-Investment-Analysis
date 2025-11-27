import './Header.css'

export default function Header() {
  return (
    <header className="header">
      <div className="header-content">
        <div className="logo-section">
          <div className="logo">
            <span className="logo-icon">📊</span>
          </div>
          <div className="logo-text">
            <h1>Deep Investment Analysis</h1>
            <p>AI-Powered Market Intelligence</p>
          </div>
        </div>
      </div>
      <div className="header-accent"></div>
    </header>
  )
}

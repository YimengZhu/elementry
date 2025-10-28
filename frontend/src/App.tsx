import React, { useState } from 'react'
import Home from './components/Home'
import ModelAnalysis from './components/ModelAnalysis'
import Hyperparameter from './components/Hyperparameter'
import AnalysisMethods from './components/AnalysisMethods'
import PubChemSearch from './components/PubChemSearch'

type Page = 'home' | 'model' | 'hyperparameter' | 'analysis' | 'pubchem'

export default function App() {
  const [currentPage, setCurrentPage] = useState<Page>('home')

  const renderPage = () => {
    switch (currentPage) {
      case 'home': return <Home />
      case 'model': return <ModelAnalysis />
      case 'hyperparameter': return <Hyperparameter />
      case 'analysis': return <AnalysisMethods />
      case 'pubchem': return <PubChemSearch />
      default: return <Home />
    }
  }

  return (
    <div style={{ display: 'flex', height: '100vh', overflow: 'hidden' }}>
      {/* Sidebar */}
      <div style={{
        width: '70px',
        background: 'linear-gradient(180deg, #4a5568 0%, #2d3748 100%)',
        display: 'flex',
        flexDirection: 'column',
        alignItems: 'center',
        padding: '20px 0',
        boxShadow: '2px 0 10px rgba(0,0,0,0.1)'
      }}>
        <SidebarIcon
          icon="🏠"
          active={currentPage === 'home'}
          onClick={() => setCurrentPage('home')}
          title="Home"
        />
        <SidebarIcon
          icon="🧬"
          active={currentPage === 'model'}
          onClick={() => setCurrentPage('model')}
          title="Model Analysis"
        />
        <SidebarIcon
          icon="⚙️"
          active={currentPage === 'hyperparameter'}
          onClick={() => setCurrentPage('hyperparameter')}
          title="Hyperparameter"
        />
        <SidebarIcon
          icon="🔬"
          active={currentPage === 'analysis'}
          onClick={() => setCurrentPage('analysis')}
          title="Analysis Methods"
        />
        <SidebarIcon
          icon="🔍"
          active={currentPage === 'pubchem'}
          onClick={() => setCurrentPage('pubchem')}
          title="PubChem Search"
        />
      </div>

      {/* Main Content */}
      <div style={{
        flex: 1,
        overflow: 'auto',
        background: '#f7fafc'
      }}>
        {renderPage()}
      </div>
    </div>
  )
}

function SidebarIcon({ icon, active, onClick, title }: {
  icon: string
  active: boolean
  onClick: () => void
  title: string
}) {
  return (
    <div
      onClick={onClick}
      title={title}
      style={{
        width: '50px',
        height: '50px',
        borderRadius: '12px',
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'center',
        fontSize: '24px',
        cursor: 'pointer',
        marginBottom: '10px',
        background: active ? 'rgba(255,255,255,0.2)' : 'transparent',
        border: active ? '2px solid rgba(255,255,255,0.4)' : '2px solid transparent',
        transition: 'all 0.3s ease',
      }}
      onMouseEnter={(e) => {
        if (!active) {
          e.currentTarget.style.background = 'rgba(255,255,255,0.1)'
        }
      }}
      onMouseLeave={(e) => {
        if (!active) {
          e.currentTarget.style.background = 'transparent'
        }
      }}
    >
      {icon}
    </div>
  )
}

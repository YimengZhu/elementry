import React, { useState } from 'react'

export default function AnalysisMethods() {
  const [filePath, setFilePath] = useState('')
  const [brightgeoConfig, setBrightgeoConfig] = useState({
    outputFile: false,
    outputImage: false,
    smilesSearch: ''
  })
  const [carbonConfig, setCarbonConfig] = useState({
    outputFile: false,
    outputImage: false
  })

  return (
    <div style={{ padding: '40px', maxWidth: '1000px', margin: '0 auto' }}>
      <h1 style={{ fontSize: '32px', fontWeight: 'bold', marginBottom: '30px', color: '#1f2937' }}>
        🔬 Analysis Methods
      </h1>

      {/* File Selection */}
      <Section title="Select file for analysis" color="#86efac">
        <div style={{ display: 'flex', gap: '10px', alignItems: 'center' }}>
          <Label>File Path:</Label>
          <Input
            placeholder="Choose a file to analyze"
            value={filePath}
            onChange={(e) => setFilePath(e.target.value)}
            style={{ flex: 1 }}
          />
          <button style={{
            padding: '10px 20px',
            borderRadius: '8px',
            border: 'none',
            background: '#86efac',
            color: '#1f2937',
            fontWeight: '600',
            cursor: 'pointer'
          }}>
            Select File
          </button>
        </div>
      </Section>

      <div style={{ display: 'flex', flexDirection: 'column', gap: '30px', marginTop: '30px' }}>
        {/* Brightgeo Analysis */}
        <Section title="Provide Different Analysis Method" color="#fbbf24">
          <h3 style={{ fontSize: '18px', fontWeight: '600', marginBottom: '20px', color: '#1f2937' }}>
            Brightgeo Analysis
          </h3>

          <div style={{ marginBottom: '20px' }}>
            <div style={{ fontWeight: '500', marginBottom: '12px', color: '#374151' }}>
              SMILES-based Structure Search
            </div>

            <div style={{ display: 'flex', gap: '15px', marginBottom: '15px' }}>
              <label style={{ display: 'flex', alignItems: 'center', gap: '8px', cursor: 'pointer' }}>
                <input
                  type="checkbox"
                  checked={brightgeoConfig.outputFile}
                  onChange={(e) => setBrightgeoConfig({ ...brightgeoConfig, outputFile: e.target.checked })}
                  style={{ width: '18px', height: '18px' }}
                />
                <span>Output File</span>
              </label>
              <label style={{ display: 'flex', alignItems: 'center', gap: '8px', cursor: 'pointer' }}>
                <input
                  type="checkbox"
                  checked={brightgeoConfig.outputImage}
                  onChange={(e) => setBrightgeoConfig({ ...brightgeoConfig, outputImage: e.target.checked })}
                  style={{ width: '18px', height: '18px' }}
                />
                <span>Output Image</span>
              </label>
            </div>

            <button style={{
              padding: '10px 24px',
              borderRadius: '8px',
              border: 'none',
              background: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
              color: 'white',
              fontWeight: '600',
              cursor: 'pointer'
            }}>
              Start Analysis
            </button>
          </div>

          <div style={{ marginTop: '25px', paddingTop: '25px', borderTop: '2px solid #fef3c7' }}>
            <div style={{ fontWeight: '500', marginBottom: '12px', color: '#374151' }}>
              SMILES
            </div>

            <div style={{ display: 'flex', gap: '15px', marginBottom: '15px' }}>
              <label style={{ display: 'flex', alignItems: 'center', gap: '8px', cursor: 'pointer' }}>
                <input
                  type="checkbox"
                  style={{ width: '18px', height: '18px' }}
                />
                <span>Output File</span>
              </label>
              <label style={{ display: 'flex', alignItems: 'center', gap: '8px', cursor: 'pointer' }}>
                <input
                  type="checkbox"
                  style={{ width: '18px', height: '18px' }}
                />
                <span>Output Image</span>
              </label>
            </div>

            <button style={{
              padding: '10px 24px',
              borderRadius: '8px',
              border: 'none',
              background: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
              color: 'white',
              fontWeight: '600',
              cursor: 'pointer'
            }}>
              Start Analysis
            </button>
          </div>
        </Section>

        {/* Carbon Number Analysis */}
        <Section title="Carbon Number Analysis" color="#60a5fa">
          <div style={{ display: 'flex', gap: '15px', marginBottom: '20px' }}>
            <label style={{ display: 'flex', alignItems: 'center', gap: '8px', cursor: 'pointer' }}>
              <input
                type="checkbox"
                checked={carbonConfig.outputFile}
                onChange={(e) => setCarbonConfig({ ...carbonConfig, outputFile: e.target.checked })}
                style={{ width: '18px', height: '18px' }}
              />
              <span>Output File</span>
            </label>
            <label style={{ display: 'flex', alignItems: 'center', gap: '8px', cursor: 'pointer' }}>
              <input
                type="checkbox"
                checked={carbonConfig.outputImage}
                onChange={(e) => setCarbonConfig({ ...carbonConfig, outputImage: e.target.checked })}
                style={{ width: '18px', height: '18px' }}
              />
              <span>Output Image</span>
            </label>
          </div>

          <button style={{
            padding: '10px 24px',
            borderRadius: '8px',
            border: 'none',
            background: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
            color: 'white',
            fontWeight: '600',
            cursor: 'pointer'
          }}>
            Start Analysis
          </button>
        </Section>
      </div>
    </div>
  )
}

function Section({ title, color, children }: { title: string, color: string, children: React.ReactNode }) {
  return (
    <div style={{
      background: 'white',
      borderRadius: '12px',
      padding: '30px',
      boxShadow: '0 4px 6px rgba(0,0,0,0.1)',
      border: `3px solid ${color}`
    }}>
      <h2 style={{
        fontSize: '20px',
        fontWeight: '600',
        marginBottom: '25px',
        color: '#1f2937',
        paddingBottom: '15px',
        borderBottom: `2px solid ${color}`
      }}>
        {title}
      </h2>
      {children}
    </div>
  )
}

function Label({ children }: { children: React.ReactNode }) {
  return (
    <label style={{
      fontSize: '14px',
      fontWeight: '500',
      color: '#374151',
      whiteSpace: 'nowrap'
    }}>
      {children}
    </label>
  )
}

function Input({ style = {}, ...props }: any) {
  return (
    <input
      type="text"
      style={{
        padding: '10px',
        borderRadius: '8px',
        border: '1px solid #d1d5db',
        fontSize: '14px',
        outline: 'none',
        ...style
      }}
      {...props}
    />
  )
}

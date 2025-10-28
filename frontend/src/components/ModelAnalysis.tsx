import React, { useState } from 'react'

export default function ModelAnalysis() {
  const [importModel, setImportModel] = useState({
    filePath: '',
    resultPath: '',
    modelType: 'KNN'
  })

  const [customModel, setCustomModel] = useState({
    filePath: '',
    modelPath: '',
    resultSavePath: ''
  })

  return (
    <div style={{ padding: '40px', maxWidth: '1200px', margin: '0 auto' }}>
      <h1 style={{ fontSize: '32px', fontWeight: 'bold', marginBottom: '30px', color: '#1f2937' }}>
        🧬 Model Analysis
      </h1>

      <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '30px' }}>
        {/* From this study to Analysis */}
        <Section title="From this study to Analysis" color="#86efac">
          <div style={{ marginBottom: '20px' }}>
            <Label>Model Analysis for Import Models</Label>
            <Input
              placeholder="File Path"
              value={importModel.filePath}
              onChange={(e) => setImportModel({ ...importModel, filePath: e.target.value })}
            />
            <Button variant="secondary" style={{ marginTop: '8px' }}>Select File</Button>
          </div>

          <div style={{ marginBottom: '20px' }}>
            <Label>Result Path</Label>
            <Input
              placeholder="Result Path"
              value={importModel.resultPath}
              onChange={(e) => setImportModel({ ...importModel, resultPath: e.target.value })}
            />
            <Button variant="secondary" style={{ marginTop: '8px' }}>Select Path</Button>
          </div>

          <div style={{ marginBottom: '20px' }}>
            <Label>Inner Model Select</Label>
            <select
              value={importModel.modelType}
              onChange={(e) => setImportModel({ ...importModel, modelType: e.target.value })}
              style={{
                width: '100%',
                padding: '10px',
                borderRadius: '8px',
                border: '1px solid #d1d5db',
                fontSize: '14px'
              }}
            >
              <option>KNN</option>
              <option>Random Forest</option>
              <option>SVM</option>
              <option>Neural Network</option>
            </select>
          </div>

          <Button>Start to Analysis</Button>
        </Section>

        {/* Load Custom Model to Analysis */}
        <Section title="Load Custom Model to Analysis" color="#fbbf24">
          <div style={{ marginBottom: '20px' }}>
            <Label>File Path</Label>
            <Input
              placeholder="File Path"
              value={customModel.filePath}
              onChange={(e) => setCustomModel({ ...customModel, filePath: e.target.value })}
            />
            <Button variant="secondary" style={{ marginTop: '8px' }}>Select File</Button>
          </div>

          <div style={{ marginBottom: '20px' }}>
            <Label>Model Path</Label>
            <Input
              placeholder="Model Path"
              value={customModel.modelPath}
              onChange={(e) => setCustomModel({ ...customModel, modelPath: e.target.value })}
            />
            <Button variant="secondary" style={{ marginTop: '8px' }}>Select Model</Button>
          </div>

          <div style={{ marginBottom: '20px' }}>
            <Label>Result Save Path</Label>
            <Input
              placeholder="Result Save Path"
              value={customModel.resultSavePath}
              onChange={(e) => setCustomModel({ ...customModel, resultSavePath: e.target.value })}
            />
            <Button variant="secondary" style={{ marginTop: '8px' }}>Select Path</Button>
          </div>

          <Button>Start to Analysis</Button>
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
      display: 'block',
      fontSize: '14px',
      fontWeight: '500',
      marginBottom: '8px',
      color: '#374151'
    }}>
      {children}
    </label>
  )
}

function Input({ placeholder, value, onChange }: any) {
  return (
    <input
      type="text"
      placeholder={placeholder}
      value={value}
      onChange={onChange}
      style={{
        width: '100%',
        padding: '10px',
        borderRadius: '8px',
        border: '1px solid #d1d5db',
        fontSize: '14px',
        outline: 'none',
        transition: 'border 0.2s'
      }}
    />
  )
}

function Button({ children, variant = 'primary', style = {} }: any) {
  const isPrimary = variant === 'primary'
  return (
    <button style={{
      padding: '12px 24px',
      borderRadius: '8px',
      border: 'none',
      fontSize: '14px',
      fontWeight: '600',
      cursor: 'pointer',
      background: isPrimary ? 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)' : '#e5e7eb',
      color: isPrimary ? 'white' : '#374151',
      transition: 'all 0.2s',
      ...style
    }}>
      {children}
    </button>
  )
}

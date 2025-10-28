import React, { useState } from 'react'

export default function PubChemSearch() {
  const [inchiKey, setInchiKey] = useState('')
  const [smilesColumn, setSmilesColumn] = useState('')
  const [moleculeFile, setMoleculeFile] = useState('')
  const [savePath, setSavePath] = useState('')

  return (
    <div style={{ padding: '40px', maxWidth: '1000px', margin: '0 auto' }}>
      <h1 style={{ fontSize: '32px', fontWeight: 'bold', marginBottom: '30px', color: '#1f2937' }}>
        🔍 Through PubChem Search SMILES
      </h1>

      <div style={{ display: 'flex', flexDirection: 'column', gap: '30px' }}>
        {/* InChiKey to SMILES */}
        <Section title="InChiKey to SMILES" color="#86efac">
          <div style={{ marginBottom: '20px' }}>
            <Label>File Path</Label>
            <div style={{ display: 'flex', gap: '10px' }}>
              <Input
                placeholder="Select InChiKey file"
                value={inchiKey}
                onChange={(e) => setInchiKey(e.target.value)}
              />
              <button style={{
                padding: '10px 20px',
                borderRadius: '8px',
                border: 'none',
                background: '#86efac',
                color: '#1f2937',
                fontWeight: '600',
                cursor: 'pointer',
                whiteSpace: 'nowrap'
              }}>
                Select File
              </button>
            </div>
          </div>

          <div style={{ marginBottom: '20px' }}>
            <Label>InChiKey Column Name</Label>
            <Input
              placeholder="Enter column name"
              value={smilesColumn}
              onChange={(e) => setSmilesColumn(e.target.value)}
            />
          </div>

          <button style={{
            padding: '12px 24px',
            borderRadius: '8px',
            border: 'none',
            background: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
            color: 'white',
            fontWeight: '600',
            cursor: 'pointer'
          }}>
            Start to Convert
          </button>
        </Section>

        {/* Compound Boiling Point Search/Predict */}
        <Section title="Compound Boiling Point Search/Predict" color="#fbbf24">
          <div style={{ marginBottom: '20px' }}>
            <Label>SMILES</Label>
            <textarea
              placeholder="Enter SMILES notation"
              style={{
                width: '100%',
                padding: '10px',
                borderRadius: '8px',
                border: '1px solid #d1d5db',
                fontSize: '14px',
                minHeight: '80px',
                fontFamily: 'monospace',
                resize: 'vertical'
              }}
            />
          </div>

          <button style={{
            padding: '12px 24px',
            borderRadius: '8px',
            border: 'none',
            background: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
            color: 'white',
            fontWeight: '600',
            cursor: 'pointer'
          }}>
            Search/Predict
          </button>
        </Section>

        {/* Molecular 2D Structure Draw */}
        <Section title="Molecular 2D Structure Draw" color="#60a5fa">
          <h3 style={{ fontSize: '16px', fontWeight: '600', marginBottom: '20px', color: '#374151' }}>
            Batch Drawing of Molecular Structures
          </h3>

          <div style={{ marginBottom: '20px' }}>
            <Label>File Path</Label>
            <div style={{ display: 'flex', gap: '10px' }}>
              <Input
                placeholder="Select molecule file"
                value={moleculeFile}
                onChange={(e) => setMoleculeFile(e.target.value)}
              />
              <button style={{
                padding: '10px 20px',
                borderRadius: '8px',
                border: 'none',
                background: '#60a5fa',
                color: 'white',
                fontWeight: '600',
                cursor: 'pointer',
                whiteSpace: 'nowrap'
              }}>
                Select File
              </button>
            </div>
          </div>

          <div style={{ marginBottom: '20px' }}>
            <Label>SMILES Column</Label>
            <Input
              placeholder="Enter SMILES column name"
            />
          </div>

          <div style={{ marginBottom: '25px' }}>
            <Label>Save Path</Label>
            <div style={{ display: 'flex', gap: '10px' }}>
              <Input
                placeholder="Select save location"
                value={savePath}
                onChange={(e) => setSavePath(e.target.value)}
              />
              <button style={{
                padding: '10px 20px',
                borderRadius: '8px',
                border: 'none',
                background: '#60a5fa',
                color: 'white',
                fontWeight: '600',
                cursor: 'pointer',
                whiteSpace: 'nowrap'
              }}>
                Select Folder
              </button>
            </div>
          </div>

          <button style={{
            padding: '12px 24px',
            borderRadius: '8px',
            border: 'none',
            background: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
            color: 'white',
            fontWeight: '600',
            cursor: 'pointer'
          }}>
            Start Draw
          </button>

          {/* Preview Area */}
          <div style={{
            marginTop: '30px',
            padding: '40px',
            background: '#f9fafb',
            borderRadius: '8px',
            border: '2px dashed #d1d5db',
            textAlign: 'center',
            color: '#9ca3af'
          }}>
            <div style={{ fontSize: '48px', marginBottom: '10px' }}>🧪</div>
            <div>Molecular structure preview will appear here</div>
          </div>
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

function Input({ ...props }: any) {
  return (
    <input
      type="text"
      style={{
        width: '100%',
        padding: '10px',
        borderRadius: '8px',
        border: '1px solid #d1d5db',
        fontSize: '14px',
        outline: 'none'
      }}
      {...props}
    />
  )
}

import React, { useState } from 'react'

export default function Hyperparameter() {
  const [config, setConfig] = useState({
    kNeighborsMin: '1',
    kNeighborsMax: '10',
    weightType: 'uniform',
    trainDataPath: '',
    trainSetRatio: '0.8',
    evaluationMethod: 'Accuracy',
    modelSavePath: ''
  })

  return (
    <div style={{ padding: '40px', maxWidth: '1000px', margin: '0 auto' }}>
      <h1 style={{ fontSize: '32px', fontWeight: 'bold', marginBottom: '30px', color: '#1f2937' }}>
        ⚙️ Hyperparameter Chaos
      </h1>

      <div style={{ display: 'flex', flexDirection: 'column', gap: '30px' }}>
        {/* Model Hyperparameter */}
        <Section title="Model Hyperparameter" color="#86efac">
          <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '20px' }}>
            <div>
              <Label>K-Neighbors Range (Min)</Label>
              <Input
                type="number"
                value={config.kNeighborsMin}
                onChange={(e) => setConfig({ ...config, kNeighborsMin: e.target.value })}
              />
            </div>
            <div>
              <Label>K-Neighbors Range (Max)</Label>
              <Input
                type="number"
                value={config.kNeighborsMax}
                onChange={(e) => setConfig({ ...config, kNeighborsMax: e.target.value })}
              />
            </div>
          </div>

          <div style={{ marginTop: '20px' }}>
            <Label>Weight Type</Label>
            <select
              value={config.weightType}
              onChange={(e) => setConfig({ ...config, weightType: e.target.value })}
              style={{
                width: '100%',
                padding: '10px',
                borderRadius: '8px',
                border: '1px solid #d1d5db',
                fontSize: '14px'
              }}
            >
              <option value="uniform">Uniform</option>
              <option value="distance">Distance</option>
            </select>
          </div>
        </Section>

        {/* Train Data Load */}
        <Section title="Train Data Load" color="#fbbf24">
          <div style={{ marginBottom: '20px' }}>
            <Label>Train Data Path</Label>
            <div style={{ display: 'flex', gap: '10px' }}>
              <Input
                placeholder="Select train data file"
                value={config.trainDataPath}
                onChange={(e) => setConfig({ ...config, trainDataPath: e.target.value })}
              />
              <button style={{
                padding: '10px 20px',
                borderRadius: '8px',
                border: 'none',
                background: '#fbbf24',
                color: 'white',
                fontWeight: '600',
                cursor: 'pointer',
                whiteSpace: 'nowrap'
              }}>
                Select Folder
              </button>
            </div>
          </div>

          <div>
            <Label>Train Set Ratio</Label>
            <Input
              type="number"
              step="0.1"
              min="0"
              max="1"
              value={config.trainSetRatio}
              onChange={(e) => setConfig({ ...config, trainSetRatio: e.target.value })}
            />
          </div>
        </Section>

        {/* Model Evaluation and Save */}
        <Section title="Model Evaluation and Save" color="#60a5fa">
          <div style={{ marginBottom: '20px' }}>
            <Label>Model Evaluation Methods</Label>
            <select
              value={config.evaluationMethod}
              onChange={(e) => setConfig({ ...config, evaluationMethod: e.target.value })}
              style={{
                width: '100%',
                padding: '10px',
                borderRadius: '8px',
                border: '1px solid #d1d5db',
                fontSize: '14px'
              }}
            >
              <option>Accuracy</option>
              <option>Precision</option>
              <option>Recall</option>
              <option>F1-Score</option>
              <option>ROC-AUC</option>
            </select>
          </div>

          <div style={{ marginBottom: '25px' }}>
            <Label>Model Save Path</Label>
            <div style={{ display: 'flex', gap: '10px' }}>
              <Input
                placeholder="Select save location"
                value={config.modelSavePath}
                onChange={(e) => setConfig({ ...config, modelSavePath: e.target.value })}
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
                Select Path
              </button>
            </div>
          </div>

          <button style={{
            width: '100%',
            padding: '14px',
            borderRadius: '8px',
            border: 'none',
            background: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
            color: 'white',
            fontSize: '16px',
            fontWeight: '600',
            cursor: 'pointer'
          }}>
            Start Train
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

function Input({ type = 'text', ...props }: any) {
  return (
    <input
      type={type}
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

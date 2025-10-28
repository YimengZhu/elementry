import React from 'react'

export default function Home() {
  return (
    <div style={{
      display: 'flex',
      flexDirection: 'column',
      alignItems: 'center',
      justifyContent: 'center',
      minHeight: '100vh',
      padding: '40px',
      background: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)'
    }}>
      <div style={{
        background: 'white',
        borderRadius: '20px',
        padding: '60px',
        boxShadow: '0 20px 60px rgba(0,0,0,0.3)',
        textAlign: 'center',
        maxWidth: '600px',
        border: '3px solid #fbbf24'
      }}>
        {/* Logo Placeholder */}
        <div style={{
          width: '150px',
          height: '150px',
          margin: '0 auto 30px',
          background: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
          borderRadius: '50%',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
          fontSize: '64px',
          fontWeight: 'bold',
          color: 'white',
          boxShadow: '0 10px 30px rgba(102,126,234,0.3)'
        }}>
          ⚡
        </div>

        <h1 style={{
          fontSize: '42px',
          fontWeight: 'bold',
          margin: '0 0 10px',
          background: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
          WebkitBackgroundClip: 'text',
          WebkitTextFillColor: 'transparent',
          backgroundClip: 'text'
        }}>
          Elementary for GC×GC
        </h1>

        <p style={{
          fontSize: '16px',
          color: '#6b7280',
          lineHeight: '1.6',
          margin: '20px 0'
        }}>
          A rapid analysis software for comprehensive<br />
          two-dimensional gas chromatography
        </p>

        <div style={{
          display: 'inline-block',
          background: '#f3f4f6',
          padding: '8px 20px',
          borderRadius: '20px',
          fontSize: '14px',
          color: '#6b7280',
          marginTop: '10px'
        }}>
          Version 1.0.0
        </div>

        <div style={{
          marginTop: '40px',
          paddingTop: '30px',
          borderTop: '2px solid #e5e7eb',
          fontSize: '14px',
          color: '#9ca3af'
        }}>
          Select an option from the sidebar to get started
        </div>
      </div>
    </div>
  )
}

/**
 * Tests for String Calculator React Component
 * Following TDD methodology for frontend implementation
 * 
 * Author: Rakshith Vikramraj
 * Version: 1.0
 */

import { render, screen, fireEvent, waitFor } from '@testing-library/react'
import { describe, it, expect, vi, beforeEach } from 'vitest'
import { StringCalculator } from './StringCalculator'

// Mock fetch for API calls
const mockFetch = vi.fn()
global.fetch = mockFetch

describe('StringCalculator Component', () => {
  beforeEach(() => {
    mockFetch.mockClear()
  })

  // =============================================================================
  // ITERATION 0: Basic Component Structure and Empty String
  // =============================================================================

  it('should render the component with title', () => {
    render(<StringCalculator />)
    expect(screen.getByText('String Calculator')).toBeInTheDocument()
  })

  it('should render input field for numbers', () => {
    render(<StringCalculator />)
    expect(screen.getByLabelText(/numbers/i)).toBeInTheDocument()
  })

  it('should render calculate button', () => {
    render(<StringCalculator />)
    expect(screen.getByRole('button', { name: /calculate/i })).toBeInTheDocument()
  })

  it('should render result display area', () => {
    render(<StringCalculator />)
    expect(screen.getByText(/result/i)).toBeInTheDocument()
  })

  it('should handle empty string input and return 0', async () => {
    mockFetch.mockResolvedValueOnce({
      ok: true,
      json: async () => ({ result: 0, input: '', success: true })
    })

    render(<StringCalculator />)
    
    const input = screen.getByLabelText(/numbers/i)
    const button = screen.getByRole('button', { name: /calculate/i })
    
    fireEvent.change(input, { target: { value: '' } })
    fireEvent.click(button)

    await waitFor(() => {
      expect(screen.getByText('0')).toBeInTheDocument()
    })

    expect(mockFetch).toHaveBeenCalledWith('http://localhost:8000/calculate', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ numbers: '' })
    })
  })

  it('should display loading state during calculation', async () => {
    mockFetch.mockImplementationOnce(() => 
      new Promise(resolve => setTimeout(() => resolve({
        ok: true,
        json: async () => ({ result: 0, input: '', success: true })
      }), 100))
    )

    render(<StringCalculator />)
    
    const input = screen.getByLabelText(/numbers/i)
    const button = screen.getByRole('button', { name: /calculate/i })
    
    fireEvent.change(input, { target: { value: '' } })
    fireEvent.click(button)

    expect(screen.getByRole('button', { name: /calculating/i })).toBeInTheDocument()
    
    await waitFor(() => {
      expect(screen.getByText('0')).toBeInTheDocument()
    })
  })
})

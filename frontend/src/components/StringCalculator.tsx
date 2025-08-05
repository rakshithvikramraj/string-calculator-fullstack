/**
 * String Calculator React Component
 * Frontend implementation following TDD methodology
 * 
 * Author: Rakshith Vikramraj
 * Version: 1.0
 */

import React, { useState } from 'react'

interface CalculationResult {
  result: number
  input: string
  success: boolean
}

interface ErrorResult {
  success: false
  error: string
  input: string
}

export const StringCalculator: React.FC = () => {
  const [numbers, setNumbers] = useState('')
  const [result, setResult] = useState<number | null>(null)
  const [isLoading, setIsLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)

  const handleCalculate = async () => {
    setIsLoading(true)
    setError(null)
    
    try {
      const response = await fetch('http://localhost:8000/calculate', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ numbers })
      })

      if (response.ok) {
        const data: CalculationResult = await response.json()
        setResult(data.result)
      } else {
        const errorData: ErrorResult = await response.json()
        setError(errorData.error || 'An error occurred')
      }
    } catch (err) {
      setError('Failed to connect to the server')
    } finally {
      setIsLoading(false)
    }
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100 py-12 px-4 sm:px-6 lg:px-8">
      <div className="max-w-md mx-auto bg-white rounded-xl shadow-lg p-8">
        <div className="text-center mb-8">
          <h1 className="text-3xl font-bold text-gray-900 mb-2">
            String Calculator
          </h1>
          <p className="text-gray-600">
            Enter numbers separated by delimiters to calculate their sum
          </p>
        </div>

        <div className="space-y-6">
          <div>
            <label 
              htmlFor="numbers" 
              className="block text-sm font-medium text-gray-700 mb-2"
            >
              Numbers
            </label>
            <textarea
              id="numbers"
              value={numbers}
              onChange={(e) => setNumbers(e.target.value)}
              placeholder="e.g., 1,2,3 or //[;]\n1;2;3"
              className="w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 resize-none"
              rows={4}
            />
          </div>

          <button
            onClick={handleCalculate}
            disabled={isLoading}
            className="w-full bg-indigo-600 text-white py-2 px-4 rounded-md hover:bg-indigo-700 focus:outline-none focus:ring-2 focus:ring-indigo-500 focus:ring-offset-2 disabled:opacity-50 disabled:cursor-not-allowed transition-colors"
          >
            {isLoading ? 'Calculating...' : 'Calculate'}
          </button>

          <div className="mt-6">
            <h3 className="text-lg font-medium text-gray-900 mb-2">Result:</h3>
            <div className="bg-gray-50 rounded-md p-4 text-center">
              {isLoading ? (
                <span className="text-gray-500">Calculating...</span>
              ) : error ? (
                <span className="text-red-600 font-medium">{error}</span>
              ) : result !== null ? (
                <span className="text-2xl font-bold text-indigo-600">{result}</span>
              ) : (
                <span className="text-gray-400">Enter numbers and click Calculate</span>
              )}
            </div>
          </div>
        </div>

        <div className="mt-8 text-xs text-gray-500">
          <p className="mb-2"><strong>Supported features:</strong></p>
          <ul className="space-y-1 text-left">
            <li>• Empty string returns 0</li>
            <li>• Single and multiple numbers</li>
            <li>• Custom delimiters: //[delimiter]\nnumbers</li>
            <li>• Multiple delimiters: //[delim1][delim2]\nnumbers</li>
            <li>• Numbers ≥ 1000 are ignored</li>
            <li>• Negative numbers throw errors</li>
          </ul>
        </div>
      </div>
    </div>
  )
}

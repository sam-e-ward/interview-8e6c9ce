import React, { useState, useEffect } from 'react'

export function SpinGame(props) {
  const [score, setScore] = useState(0)
  const [n_spins, setNSpins] = useState(0)
  const [message, setMessage] = useState("You haven't reached 5 yet")

  useEffect(() => {
    if (score > 5) {
      setMessage(`You reached 5 in ${n_spins} spins!${n_spins === 6 ? ' Amazing!' : ''}`)
      setScore(0)
      setNSpins(0)
    }
  }, [])

  const addNumber = () => {
    setNSpins(n_spins + 1)
    setScore(score + Math.random())
  }

  return (
    <div>
      <p>{score}</p>
      <button onClick={addNumber}> Spin the wheel </button>
      <p>{message}</p>
    </div>
  )
}

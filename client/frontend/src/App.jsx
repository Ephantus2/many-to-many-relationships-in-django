import { useState } from 'react'
import './App.css'
import {BrowserRouter as Router, Routes, Route} from 'react-router-dom'
import Movies from './Movies'

function App() {
  return (
<Router>
  <Routes>
    <Route path='/' element={<Movies />} />
  </Routes>
</Router>
  )
}

export default App

import React, {useState, useEffect} from 'react'

const Movies = () => {
    const [movies, setMovies] = useState([])

    const getMovies = async () => {
        try{
          const response = await fetch("http://127.0.0.1:8000/api/")

          const data = await response.json()
          setMovies(data)
          console.log(data)
        }catch(err){
            console.error(err)
        }
    }

    useEffect(() => {
        getMovies()
    }, [])
  return (
    <div>
        {movies.map((movie, index) => {
          return(<div>
            <div>Title: {movie.title}</div>
            <div>Release year: {movie.release_year}</div>
            <div>Actor: {movie.actor_details.name} Age:({movie.actor_details.age}) years old</div>
          </div>)
        })}
    </div>
  )
}

export default Movies
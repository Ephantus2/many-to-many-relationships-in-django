import React, { useState, useEffect } from "react";

const Movies = () => {
  const [movies, setMovies] = useState([]);

  //fetch data from backend api and update movies

  const getMovies = async () => {
    try {
      const response = await fetch("http://127.0.0.1:8000/api/");

      const data = await response.json();
      setMovies(data);
      console.log(data);
    } catch (err) {
      console.error(err);
    }
  };

  //display all movies in the database on render

  useEffect(() => {
    getMovies();
  }, []);

  //html
  return (
    <div>
      {movies.map((movie, index) => {
        return (
          <div>
            <h1>Movie</h1>
            <div>Title: {movie.title}</div>
            <div>Release year: {movie.release_year}</div>
            <div>
              Actor: {movie.actor_details.name} Age:({movie.actor_details.age})
              years old
            </div>
            <div>
              {movie.viewers.length > 0 && <h4>Viewers</h4>}
              {movie.viewers.map((viewer, index) => {
                return (
                  <>
                    <p>Name: {viewer.name}</p>
                    <p>Country: {viewer.country}</p>
                  </>
                );
              })}
            </div>
          </div>
        );
      })}
    </div>
  );
};

export default Movies;

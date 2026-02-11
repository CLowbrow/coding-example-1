# Task Instructions

## As an engineer, you have been asked by a product manager to implement a search bar for a user to be able to search for cities from our database.

You can make the following assumptions

- The type of matching is up to the engineer’s discretion.
    - Example: A user types in `San`. How this string matches a city, country, description or population count is up to the engineer.
- The initial database data is static
    - We can make the assumption that the data in the database is stable and static - and not changing on the fly.
- There is NO authentication / authorization needed for this challenge.

For this challenge, we will ask you to work on a city search full stack feature. Your environment is already set up with the following

- The frontend is set up with Vite / React. The frontend server should work as is
- The backend is set up with Flask. The backend server should work as is. The database connection is also pre-set up for you.
- You are provided with a sqlite database that is pre-seeded with data needed for searching through the city.

Consider this UI and list of features: Please take up to 3 hours to complete as many features as possible. Treat this as if you were creating a proof of concept to present to your peers! Only the features in the required table must be present in the pull-request before submitting for feedback. Otherwise, submit as many of the features as you see as necessary.

### Required

- Search by city name
    - The user can enter in any string of text , click the search icon and get a table of results of all cities whos name matches the string of text.
- Search by population count
    - The user can enter in any string of numbers, click the search icon and get a table of results of all cities who’s population count matches the entered in number
- Search by description
    - The user can enter in any string of text, click the search icon and get a table of results of all cities who’s description matches the entered in text
- Search by country name
    - The user can enter in any string of text, click the search icon, and get a table of results of all cities who’s country name matches in the entered text.
- Tests
    - For any new endpoint or helper function, feel empowered to add any tests as you see fit!
    
### Nice to have features

- Multi-field search
    - A user should be able to enter in multiple strings of text that searches over different fields. Example syntax
        - “Japan, 100000” would return all cities in Japan, with a population of 100,000 people
- Population fuzzy search with operators `<` , `>` , `=` , `<=` , `>=`
    - A user should be able to enter in some number to search and return all cities with a population that matches the equation. Example syntax
        - “100000 >” would return all cities with a population less than 100,000
- Table sorting
    - On each of the columns, allow the user to sort the data in the columns by ascending or descending order.
    - The user should be able to reset sorting of each column to the default - whatever order the query returned the data in.
- Allow the user to determine how many results to show on the page at a time.
- Search match highlight
    - In the appropriate column, highlight the portion of the text that matches the search query
- Dynamically update the table as the user updates the search query
- Allow the user to share a link to the search with another user


const searchBtn = document.getElementById('album-search-btn');
const searchBar = document.getElementById('album-search-bar');

searchBtn.addEventListener("click", async () => {
    const searchText = searchBar.value.trim();

    const response = await fetch("http://127.0.0", {
        method: POST,
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({ query: searchText })
    });

    const data = await response.json();
    console.log("Python replied: ", data);
});
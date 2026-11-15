const searchBtn = document.getElementById('album-search-btn');
const searchBar = document.getElementById('album-search-bar');
const albumImage = document.getElementById('albumImage');


searchBtn.addEventListener('click', vocaDB_searchAlbum);

async function vocaDB_searchAlbum() {
    try {
        const userString = searchBar.value.trim();
        const response = await fetch(`https://vocadb.net/api/albums?query=${encodeURIComponent(userString)}&maxResults=1&nameMatchMode=Auto&fields=MainPicture`);

        if(!response.ok) {
            throw new Error("Failed to fetch album resource.");
        }

        const data = await response.json();
        console.log(data);

        const img = data.items[0].mainPicture.urlSmallThumb;
        albumImage.src = img;
        albumImage.style.display = "block";
    }
    catch(error) {
        console.error(error);
    }
}
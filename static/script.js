const searchBtn = document.getElementById('album-search-btn');
const searchBar = document.getElementById('album-search-bar');
const albumImage = document.getElementById('albumImage');
const albumName = document.getElementById('albumName');
const albumArtist = document.getElementById('albumArtist');


searchBtn.addEventListener('click', vocaDB_searchAlbum);

async function vocaDB_searchAlbum() {
    try {
        searchBtn.disabled = true;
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

        const alb_name = data.items[0].defaultName;
        albumName.textContent = alb_name;

        const art_name = data.items[0].artistString;
        albumArtist.textContent = art_name;

        await sleep(1000);
        searchBtn.disabled = false;
        
    }
    catch(error) {
        console.error(error);
    }
}

function sleep(ms) {
    return new Promise(resolve => setTimeout(resolve, ms));
}
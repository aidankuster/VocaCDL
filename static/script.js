// .html document elements
const searchBtn = document.getElementById('album-search-btn');
const searchBar = document.getElementById('album-search-bar');
/*const albumImage = document.getElementById('albumImage');
const albumName = document.getElementById('albumName');
const albumArtist = document.getElementById('albumArtist');*/
const resultsText = document.getElementById('resultsText');
const selectBtn = document.getElementById('album-select-btn');

searchBtn.addEventListener('click', vocaDB_searchAlbum);

async function vocaDB_searchAlbum() {
    try {
        searchBtn.disabled = true;

        const userString = searchBar.value.trim();
        const response = await fetch(`https://vocadb.net/api/albums?query=${encodeURIComponent(userString)}&maxResults=3&nameMatchMode=Auto&fields=MainPicture`);

        if(!response.ok) {
            throw new Error("Failed to fetch album resource.");
        }

        const data = await response.json();
        console.log(data);

        loadAlbumCards(data);

        /*const img = data.items[0].mainPicture.urlSmallThumb;
        albumImage.src = img;
        albumImage.style.display = "block";

        const alb_name = data.items[0].defaultName;
        albumName.textContent = alb_name;

        const art_name = data.items[0].artistString;
        albumArtist.textContent = art_name;

        selectBtn.hidden = false;

        await sleep(1000);
        searchBtn.disabled = false;*/
        
    }
    catch(error) {
        console.error(error);
    }
}

async function loadAlbumCards(data) {
    const container = document.getElementById('album-container');
    const template = document.getElementById('album-template');
    container.innerHTML = "";

    for(let i = 0; i < data.items.length; i++) {
        const clone = template.content.cloneNode(true);

        clone.querySelector("button").hidden = false;
        clone.querySelector("img").src = data.items[i].mainPicture.urlSmallThumb
        clone.querySelector("h2").textContent = data.items[i].defaultName;
        clone.querySelector("h3").textContent = data.items[i].artistString;

        container.appendChild(clone);
    }

    await sleep(1000);
    searchBtn.disabled = false;
}

function sleep(ms) {
    return new Promise(resolve => setTimeout(resolve, ms));
}